#!/usr/bin/env bash
# Update every offline mirror (shallow, no history kept) and rebuild manifest.json.
# Usage (git-bash):  bash /c/Users/FaZeF/kruusade-roadmap/offline/update.sh
set -u
OFF="$(cd "$(dirname "$0")" && (pwd -W 2>/dev/null || pwd))"   # C:/... form for native git/python
fail=0
for d in "$OFF"/sources/* "$OFF"/tools/theodinproject; do
  [ -d "$d/.git" ] || continue
  name="$(basename "$d")"
  echo "== $name"
  # depth-1 fetch + hard reset keeps the clone shallow (a plain 'git pull' would also work
  # but slowly accumulates history). Sparse-checkout settings are preserved.
  if git -C "$d" fetch -q --depth 1 origin HEAD && git -C "$d" reset -q --hard FETCH_HEAD; then
    git -C "$d" log -1 --format='   now at %h (%cs) %s'
  else
    echo "   !! update failed for $name (offline? repo moved?) - keeping existing copy"; fail=1
  fi
done
# drop orphaned objects so disk usage stays small
for d in "$OFF"/sources/* "$OFF"/tools/theodinproject; do
  [ -d "$d/.git" ] && git -C "$d" gc -q --prune=now 2>/dev/null
done
echo "== rebuilding manifest"
python "$OFF/build_manifest.py" || fail=1
exit $fail
