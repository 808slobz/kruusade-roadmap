// Kruusade Roadmap: thin Rust layer.
// Everything vault-related (parsing notes, progress, streaks) lives in TypeScript (src/lib/) so the
// future Discord bot can reuse it in Node. Rust only offers safe file access inside the project
// folder, plus password hashing.
use argon2::{
    password_hash::{rand_core::OsRng, PasswordHash, PasswordHasher, PasswordVerifier, SaltString},
    Argon2,
};
use serde::Serialize;
use std::{
    fs,
    io::Write,
    path::{Component, Path, PathBuf},
};
use tauri::Manager;

struct Root(PathBuf);

/// Project root = the folder holding `vault/` and `data/index.json`.
/// KRUUSADE_ROOT wins; otherwise walk up from the exe and from the working directory.
fn find_root() -> Option<PathBuf> {
    if let Ok(p) = std::env::var("KRUUSADE_ROOT") {
        let p = PathBuf::from(p);
        if p.join("data/index.json").exists() {
            return Some(p);
        }
    }
    let mut starts = vec![];
    if let Ok(exe) = std::env::current_exe() {
        starts.push(exe);
    }
    if let Ok(cwd) = std::env::current_dir() {
        starts.push(cwd);
    }
    for s in starts {
        for dir in s.ancestors() {
            if dir.join("vault").is_dir() && dir.join("data/index.json").is_file() {
                return Some(dir.to_path_buf());
            }
        }
    }
    None
}

/// Relative path only, no `..`, no drive letters.
fn resolve(root: &Path, rel: &str) -> Result<PathBuf, String> {
    let p = Path::new(rel);
    if p.components().any(|c| !matches!(c, Component::Normal(_))) {
        return Err(format!("path not allowed: {rel}"));
    }
    Ok(root.join(p))
}

/// Writes are limited to markdown notes inside vault/.
fn resolve_writable(root: &Path, rel: &str) -> Result<PathBuf, String> {
    if !rel.starts_with("vault/") || !rel.ends_with(".md") {
        return Err(format!("write not allowed: {rel}"));
    }
    resolve(root, rel)
}

fn root_of<'a>(state: &'a tauri::State<'_, Root>) -> &'a Path {
    &state.0
}

#[tauri::command]
fn root_path(state: tauri::State<Root>) -> String {
    root_of(&state).display().to_string()
}

#[tauri::command]
fn fs_read(state: tauri::State<Root>, rel: String) -> Result<String, String> {
    fs::read_to_string(resolve(root_of(&state), &rel)?).map_err(|e| format!("{rel}: {e}"))
}

#[tauri::command]
fn fs_read_many(state: tauri::State<Root>, rels: Vec<String>) -> Vec<Option<String>> {
    let root = root_of(&state);
    rels.iter()
        .map(|r| resolve(root, r).ok().and_then(|p| fs::read_to_string(p).ok()))
        .collect()
}

#[tauri::command]
fn fs_exists(state: tauri::State<Root>, rel: String) -> bool {
    resolve(root_of(&state), &rel).map(|p| p.exists()).unwrap_or(false)
}

#[derive(Serialize)]
struct Entry {
    name: String,
    dir: bool,
}

#[tauri::command]
fn fs_list(state: tauri::State<Root>, rel: String) -> Result<Vec<Entry>, String> {
    let dir = resolve(root_of(&state), &rel)?;
    let mut out = vec![];
    for e in fs::read_dir(&dir).map_err(|e| format!("{rel}: {e}"))?.flatten() {
        out.push(Entry {
            name: e.file_name().to_string_lossy().into_owned(),
            dir: e.path().is_dir(),
        });
    }
    out.sort_by(|a, b| a.name.cmp(&b.name));
    Ok(out)
}

#[tauri::command]
fn fs_write(state: tauri::State<Root>, rel: String, content: String) -> Result<(), String> {
    let p = resolve_writable(root_of(&state), &rel)?;
    // write to a temp file then rename, so a crash never leaves half a note
    let tmp = p.with_extension("md.tmp");
    fs::write(&tmp, content).map_err(|e| e.to_string())?;
    fs::rename(&tmp, &p).map_err(|e| e.to_string())
}

#[tauri::command]
fn fs_append(state: tauri::State<Root>, rel: String, content: String) -> Result<(), String> {
    let p = resolve_writable(root_of(&state), &rel)?;
    let mut f = fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(p)
        .map_err(|e| e.to_string())?;
    f.write_all(content.as_bytes()).map_err(|e| e.to_string())
}

// ---------- auth: only an Argon2id hash is stored, in %APPDATA%\com.kruusade.roadmap\auth.json ----------
fn auth_file(app: &tauri::AppHandle) -> Result<PathBuf, String> {
    let dir = app.path().app_data_dir().map_err(|e| e.to_string())?;
    fs::create_dir_all(&dir).map_err(|e| e.to_string())?;
    Ok(dir.join("auth.json"))
}

fn stored_hash(app: &tauri::AppHandle) -> Option<String> {
    let t = fs::read_to_string(auth_file(app).ok()?).ok()?;
    let v: serde_json::Value = serde_json::from_str(&t).ok()?;
    v.get("hash")?.as_str().map(String::from)
}

fn hash(pw: &str) -> Result<String, String> {
    let salt = SaltString::generate(&mut OsRng);
    Argon2::default()
        .hash_password(pw.as_bytes(), &salt)
        .map(|h| h.to_string())
        .map_err(|e| e.to_string())
}

fn verify(pw: &str, h: &str) -> bool {
    PasswordHash::new(h)
        .map(|parsed| Argon2::default().verify_password(pw.as_bytes(), &parsed).is_ok())
        .unwrap_or(false)
}

#[tauri::command]
fn auth_status(app: tauri::AppHandle) -> bool {
    stored_hash(&app).is_some()
}

/// First run: set a password. Later: changing it needs the current one.
#[tauri::command]
fn auth_set(app: tauri::AppHandle, password: String, current: Option<String>) -> Result<(), String> {
    if password.chars().count() < 8 {
        return Err("Use at least 8 characters.".into());
    }
    if let Some(h) = stored_hash(&app) {
        if !current.map(|c| verify(&c, &h)).unwrap_or(false) {
            return Err("Current password is wrong.".into());
        }
    }
    let json = serde_json::json!({ "hash": hash(&password)?, "algo": "argon2id" });
    fs::write(auth_file(&app)?, json.to_string()).map_err(|e| e.to_string())
}

#[tauri::command]
fn auth_verify(app: tauri::AppHandle, password: String) -> bool {
    // fixed small delay blunts rapid guessing
    std::thread::sleep(std::time::Duration::from_millis(350));
    stored_hash(&app).map(|h| verify(&password, &h)).unwrap_or(false)
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    let root = find_root().expect(
        "Could not find the project folder (needs vault/ and data/index.json). Set KRUUSADE_ROOT.",
    );
    tauri::Builder::default()
        .plugin(tauri_plugin_opener::init())
        .manage(Root(root))
        .setup(|app| {
            if cfg!(debug_assertions) {
                app.handle().plugin(
                    tauri_plugin_log::Builder::default()
                        .level(log::LevelFilter::Info)
                        .build(),
                )?;
            }
            Ok(())
        })
        .invoke_handler(tauri::generate_handler![
            root_path,
            fs_read,
            fs_read_many,
            fs_exists,
            fs_list,
            fs_write,
            fs_append,
            auth_status,
            auth_set,
            auth_verify
        ])
        .run(tauri::generate_context!())
        .expect("error while building tauri application");
}
