"""Build the curated FREE learning library (library.json) for the Kruusade roadmap app.

Every web link is fetched and every YouTube pick is resolved live and confirmed with oEmbed; nothing is guessed.
Run: python build_library.py      Output: library.json, library-build-log.txt
"""
import json, datetime, re
from concurrent.futures import ThreadPoolExecutor
from audit_resources import check_web
from yt_lookup import search, oembed

TODAY = datetime.date.today().isoformat()
PHASES = {0: "Foundations sprint (wk 1-5)", 1: "Frontend (wk 6-12)", 2: "Backend (wk 13-20)",
          3: "AI Engineer (wk 21-28)", 4: "Web Design (wk 29-32 or alongside 0-1)"}

# (track, phase, category, title, url, provider, why, cost-note)
# category: course | book | docs | practice | projects | tool | reference
WEB = [
 # ---------- foundations (shared) ----------
 ("foundations",0,"course","The Odin Project - Full Stack JavaScript","https://www.theodinproject.com/paths/full-stack-javascript","The Odin Project","Complete project-based curriculum (HTML/CSS/JS/React/Node). Best free spine for the whole program.",""),
 ("foundations",0,"course","freeCodeCamp Certified Full Stack Curriculum","https://www.freecodecamp.org/learn","freeCodeCamp","Interactive in-browser lessons + certifications.",""),
 ("foundations",0,"course","CS50x: Introduction to Computer Science","https://cs50.harvard.edu/x/","Harvard","Programming fundamentals (C, Python, SQL, web). Free; only the verified certificate costs money.",""),
 ("foundations",0,"course","CS50's Web Programming with Python and JavaScript","https://cs50.harvard.edu/web/","Harvard","Web apps end to end: HTML/CSS, Git, Python/Django, SQL, JS, testing.",""),
 ("foundations",0,"docs","MDN: Learn web development","https://developer.mozilla.org/en-US/docs/Learn_web_development","MDN","Structured beginner track from the reference everyone uses.",""),
 ("foundations",0,"course","The Missing Semester of Your CS Education","https://missing.csail.mit.edu/","MIT","Shell, Git, editors, debugging: the tooling nobody teaches.",""),
 ("foundations",0,"book","Pro Git (book)","https://git-scm.com/book/en/v2","git-scm.com","The official Git book, free online.",""),
 ("foundations",0,"practice","Learn Git Branching","https://learngitbranching.js.org/","pcottle","Visual, interactive Git practice.",""),
 ("foundations",0,"practice","GitHub Skills","https://skills.github.com/","GitHub","Hands-on courses that run inside real GitHub repos (Actions, Pages, PRs).",""),
 ("foundations",0,"practice","Exercism","https://exercism.org/","Exercism","Free coding exercises in 70+ languages with mentor feedback.",""),
 ("foundations",0,"reference","How DNS Works (comic)","https://howdns.works/","DNSimple","Fun explainer for the Internet section.",""),
 # ---------- frontend ----------
 ("frontend",1,"book","The Modern JavaScript Tutorial","https://javascript.info/","javascript.info","The most thorough free JS text; read alongside the roadmap.",""),
 ("frontend",1,"book","Eloquent JavaScript (4th ed.)","https://eloquentjavascript.net/","Marijn Haverbeke","Free online book with in-page exercises.",""),
 ("frontend",1,"book","You Don't Know JS Yet","https://github.com/getify/You-Dont-Know-JS","Kyle Simpson","Deep dives on scope, closures, objects, types.",""),
 ("frontend",1,"course","web.dev Learn (HTML, CSS, JS, Accessibility, Performance)","https://web.dev/learn","Google","Google Chrome team's free courses.",""),
 ("frontend",1,"docs","React: Learn","https://react.dev/learn","React team","Official interactive React tutorial.",""),
 ("frontend",1,"docs","TypeScript Handbook","https://www.typescriptlang.org/docs/handbook/intro.html","Microsoft","Official TS guide.",""),
 ("frontend",1,"course","Full Stack Open","https://fullstackopen.com/en/","University of Helsinki","React, Node, MongoDB, GraphQL, TypeScript, testing, CI. University-grade, free.",""),
 ("frontend",1,"course","Conquering Responsive Layouts","https://courses.kevinpowell.co/conquering-responsive-layouts","Kevin Powell","Free 21-day CSS layout course (free signup).",""),
 ("frontend",1,"practice","Flexbox Froggy","https://flexboxfroggy.com/","Codepip","Flexbox game.",""),
 ("frontend",1,"practice","Grid Garden","https://cssgridgarden.com/","Codepip","CSS Grid game.",""),
 ("frontend",1,"practice","Frontend Mentor (free challenges)","https://www.frontendmentor.io/challenges","Frontend Mentor","Real designs to build. Use the free challenges; Pro is optional.","free tier"),
 ("frontend",1,"projects","roadmap.sh Frontend project ideas","https://roadmap.sh/frontend/projects","roadmap.sh","Graded project briefs matched to the roadmap.",""),
 ("frontend",1,"docs","Tailwind CSS docs","https://tailwindcss.com/docs","Tailwind Labs","Utility CSS used in the app itself.",""),
 ("frontend",1,"docs","Vite guide","https://vite.dev/guide/","Vite","Build tool used by the app.",""),
 ("frontend",1,"reference","Patterns.dev","https://www.patterns.dev/","Lydia Hallie & Addy Osmani","Design, rendering and performance patterns for modern JS/React.",""),
 ("frontend",1,"docs","Vitest guide","https://vitest.dev/guide/","Vitest","Unit testing.",""),
 ("frontend",1,"docs","Playwright docs","https://playwright.dev/docs/intro","Microsoft","End-to-end browser testing.",""),
 ("frontend",1,"reference","Josh W. Comeau blog","https://www.joshwcomeau.com/","Josh W. Comeau","Free interactive CSS/React articles (his courses are paid, skip those).",""),
 # ---------- backend ----------
 ("backend",2,"docs","Node.js Learn","https://nodejs.org/en/learn","OpenJS Foundation","Official Node guide.",""),
 ("backend",2,"docs","Express guide","https://expressjs.com/en/starter/installing.html","Express","Minimal Node web framework.",""),
 ("backend",2,"practice","SQLBolt","https://sqlbolt.com/","SQLBolt","Interactive SQL lessons.",""),
 ("backend",2,"practice","Select Star SQL","https://selectstarsql.com/","Zi Chong Kao","Interactive SQL book on a real dataset.",""),
 ("backend",2,"docs","PostgreSQL Tutorial (official)","https://www.postgresql.org/docs/current/tutorial.html","PostgreSQL","Official getting-started chapters.",""),
 ("backend",2,"docs","Docker: Get started","https://docs.docker.com/get-started/","Docker","Containers from zero.",""),
 ("backend",2,"reference","MDN HTTP","https://developer.mozilla.org/en-US/docs/Web/HTTP","MDN","HTTP methods, status codes, caching, CORS.",""),
 ("backend",2,"reference","OWASP Top 10","https://owasp.org/www-project-top-ten/","OWASP","The core web security risks.",""),
 ("backend",2,"reference","OWASP Cheat Sheet Series","https://cheatsheetseries.owasp.org/","OWASP","How to do auth, sessions, passwords etc. correctly.",""),
 ("backend",2,"book","The System Design Primer","https://github.com/donnemartin/system-design-primer","Donne Martin","Scalability, caching, queues, databases.",""),
 ("backend",2,"course","Redis University","https://university.redis.io/","Redis","Free Redis courses (account needed).",""),
 ("backend",2,"projects","roadmap.sh Backend project ideas","https://roadmap.sh/backend/projects","roadmap.sh","Graded backend project briefs.",""),
 ("backend",2,"tool","Supabase (free tier)","https://supabase.com/pricing","Supabase","Free hosted Postgres + auth for projects.","free tier"),
 ("backend",2,"tool","Neon (free tier)","https://neon.com/pricing","Neon","Free serverless Postgres.","free tier"),
 ("backend",2,"tool","Render (free tier)","https://render.com/pricing","Render","Free web services for hosting APIs (sleep when idle).","free tier"),
 ("foundations",0,"tool","GitHub Pages","https://pages.github.com/","GitHub","Free static hosting for the Phase 0 portfolio.",""),
 ("frontend",1,"tool","Cloudflare Pages","https://pages.cloudflare.com/","Cloudflare","Free static/edge hosting.","free tier"),
 # ---------- AI engineer ----------
 ("ai-engineer",3,"course","Hugging Face LLM Course","https://huggingface.co/learn/llm-course","Hugging Face","Transformers, tokenizers, fine-tuning, datasets.",""),
 ("ai-engineer",3,"course","Hugging Face AI Agents Course","https://huggingface.co/learn/agents-course","Hugging Face","Agents, tools, frameworks, with certificate.",""),
 ("ai-engineer",3,"course","Hugging Face MCP Course","https://huggingface.co/learn/mcp-course","Hugging Face","Model Context Protocol from basics to building servers.",""),
 ("ai-engineer",3,"course","DeepLearning.AI Short Courses","https://www.deeplearning.ai/short-courses/","DeepLearning.AI","1-2 hour free courses: RAG, agents, evals, prompting.",""),
 ("ai-engineer",3,"course","Anthropic courses (GitHub)","https://github.com/anthropics/courses","Anthropic","API fundamentals, prompt engineering, tool use notebooks.",""),
 ("ai-engineer",3,"course","Anthropic Academy","https://anthropic.skilljar.com/","Anthropic","Free courses on Claude, MCP, Claude Code.",""),
 ("ai-engineer",3,"reference","OpenAI Cookbook","https://cookbook.openai.com/","OpenAI","Worked examples: embeddings, RAG, function calling, evals.",""),
 ("ai-engineer",3,"reference","Prompt Engineering Guide","https://www.promptingguide.ai/","DAIR.AI","Prompting techniques catalogue.",""),
 ("ai-engineer",3,"course","Google Machine Learning Crash Course","https://developers.google.com/machine-learning/crash-course","Google","ML fundamentals with exercises.",""),
 ("ai-engineer",3,"course","Practical Deep Learning for Coders","https://course.fast.ai/","fast.ai","Top-down deep learning course.",""),
 ("ai-engineer",3,"course","Neural Networks: Zero to Hero","https://karpathy.ai/zero-to-hero.html","Andrej Karpathy","Build backprop, a tokenizer and GPT from scratch.",""),
 ("ai-engineer",3,"course","LangChain Academy","https://academy.langchain.com/","LangChain","Free LangGraph/agent courses.",""),
 ("ai-engineer",3,"course","Full Stack Deep Learning: LLM Bootcamp","https://fullstackdeeplearning.com/llm-bootcamp/","FSDL","LLM app engineering lectures.",""),
 ("ai-engineer",3,"docs","Model Context Protocol docs","https://modelcontextprotocol.io/","MCP","Spec and SDK guides.",""),
 ("ai-engineer",3,"reference","Pinecone Learn","https://www.pinecone.io/learn/","Pinecone","Clear vector search / RAG explainers.",""),
 ("ai-engineer",3,"tool","Ollama","https://ollama.com/","Ollama","Run open LLMs locally for $0. Use it instead of paid APIs while learning.",""),
 ("ai-engineer",3,"tool","Gemini API free tier","https://ai.google.dev/gemini-api/docs/pricing","Google","Free-tier API key for hosted LLM calls.","free tier"),
 ("ai-engineer",3,"tool","Groq (free tier)","https://console.groq.com/docs/rate-limits","Groq","Fast free-tier inference for open models.","free tier"),
 ("ai-engineer",3,"tool","Chroma","https://docs.trychroma.com/","Chroma","Free, local open-source vector DB.",""),
 # ---------- web design ----------
 ("web-design",4,"tool","Figma (free Starter plan)","https://www.figma.com/pricing/","Figma","Design tool; Starter plan is free.","free tier"),
 ("web-design",4,"docs","Figma Learn","https://help.figma.com/hc/en-us","Figma","Official tutorials and docs.",""),
 ("web-design",4,"course","web.dev Learn Responsive Design","https://web.dev/learn/design","Google","Responsive design fundamentals.",""),
 ("web-design",4,"reference","Laws of UX","https://lawsofux.com/","Jon Yablonski","Psychology principles behind good interfaces.",""),
 ("web-design",4,"reference","Nielsen Norman Group articles","https://www.nngroup.com/articles/","NN/g","Research-backed UX articles (free; their courses are paid).",""),
 ("web-design",4,"reference","Material Design 3","https://m3.material.io/","Google","Full design system: color, type, layout, components.",""),
 ("web-design",4,"reference","Apple Human Interface Guidelines","https://developer.apple.com/design/human-interface-guidelines","Apple","Platform design principles.",""),
 ("web-design",4,"book","Practical Typography","https://practicaltypography.com/","Matthew Butterick","Free web book on typography.",""),
 ("web-design",4,"reference","Learn UI Design blog","https://www.learnui.design/blog/","Erik Kennedy","Free articles on color, type, layout (course is paid, skip it).",""),
 ("web-design",4,"reference","The A11Y Project","https://www.a11yproject.com/","A11Y Project","Accessibility checklist and patterns.",""),
 ("web-design",4,"tool","WebAIM Contrast Checker","https://webaim.org/resources/contrastchecker/","WebAIM","Check colour contrast.",""),
 ("web-design",4,"tool","Realtime Colors","https://www.realtimecolors.com/","Juxtopposed","Try palettes on a real page.",""),
 ("web-design",4,"tool","Coolors","https://coolors.co/","Coolors","Palette generator.",""),
 ("web-design",4,"tool","Type Scale","https://typescale.com/","typescale.com","Generate type scales.",""),
 ("web-design",4,"tool","Google Fonts","https://fonts.google.com/","Google","Free fonts (Outfit, Cormorant used in the app).",""),
 ("web-design",4,"reference","Awwwards (inspiration)","https://www.awwwards.com/websites/","Awwwards","Award-winning sites to study.",""),
 ("web-design",4,"docs","Storybook docs","https://storybook.js.org/docs","Storybook","Build and document a component library.",""),
 ("web-design",4,"docs","GSAP docs","https://gsap.com/docs/v3/","GSAP","Web animation (now 100% free incl. plugins).",""),
 ("web-design",4,"docs","Motion (Framer Motion) docs","https://motion.dev/docs","Motion","React animation library.",""),
]

# (track, phase, query, channel hints (any), min_minutes, why)
YT = [
 ("foundations",0,"how does the internet work full course","freeCodeCamp",60,"How the internet, HTTP and DNS work."),
 ("foundations",0,"HTML CSS full course beginner to pro SuperSimpleDev","SuperSimpleDev",300,"Complete HTML & CSS from zero, project based."),
 ("foundations",0,"JavaScript full course SuperSimpleDev","SuperSimpleDev",300,"Complete JavaScript from zero, project based."),
 ("foundations",0,"Git and GitHub for beginners crash course freeCodeCamp","freeCodeCamp",40,"Git + GitHub fundamentals."),
 ("foundations",0,"Harvard CS50 full computer science university course freeCodeCamp","freeCodeCamp",600,"The whole CS50x lecture series in one video."),
 ("foundations",0,"command line crash course beginners","freeCodeCamp|Traversy|NetworkChuck",30,"Terminal basics."),
 ("frontend",1,"Kevin Powell flexbox tutorial","Kevin Powell",15,"Flexbox explained properly."),
 ("frontend",1,"Kevin Powell CSS grid","Kevin Powell",15,"CSS Grid explained properly."),
 ("frontend",1,"JavaScript DOM manipulation full course","freeCodeCamp",90,"DOM, events, building interactive pages."),
 ("frontend",1,"async await javascript tutorial","Web Dev Simplified|Fireship|freeCodeCamp|Traversy|Net Ninja|SuperSimpleDev|Kevin Powell",8,"Async JS: callbacks, promises, async/await."),
 ("frontend",1,"React full course for beginners freeCodeCamp","freeCodeCamp",300,"Complete React course."),
 ("frontend",1,"TypeScript full course for beginners","freeCodeCamp|Dave Gray",180,"TypeScript from zero."),
 ("frontend",1,"Tailwind CSS crash course","Traversy|freeCodeCamp|Net Ninja|Tailwind",30,"Tailwind basics."),
 ("frontend",1,"web accessibility full course","freeCodeCamp|Kevin Powell",40,"Accessibility for developers."),
 ("frontend",1,"Vitest crash course","Net Ninja|MasterDotDev|Web Dev Simplified|freeCodeCamp|Traversy",4,"Unit testing JS."),
 ("backend",2,"Node.js and Express full course freeCodeCamp","freeCodeCamp",240,"Node + Express APIs."),
 ("backend",2,"SQL full course for beginners freeCodeCamp","freeCodeCamp",120,"SQL fundamentals."),
 ("backend",2,"PostgreSQL full course beginners freeCodeCamp","freeCodeCamp",120,"PostgreSQL in depth."),
 ("backend",2,"Docker tutorial for beginners TechWorld with Nana","TechWorld with Nana",60,"Containers from scratch."),
 ("backend",2,"REST API design best practices","ByteByteGo|Hussein Nasser|freeCodeCamp|Fireship|IBM",4,"Designing REST APIs."),
 ("backend",2,"session vs token authentication JWT explained","ByteByteGo|Fireship|Web Dev Simplified|Hussein Nasser|IBM|freeCodeCamp",1.5,"How auth actually works."),
 ("backend",2,"system design for beginners course","freeCodeCamp|ByteByteGo|Gaurav Sen",60,"System design fundamentals."),
 ("backend",2,"Hussein Nasser fundamentals of backend engineering","Hussein Nasser",20,"Backend communication patterns."),
 ("backend",2,"Linux for hackers beginners NetworkChuck","NetworkChuck",10,"Linux basics for running servers."),
 ("ai-engineer",3,"Andrej Karpathy intro to large language models","Andrej Karpathy",45,"How LLMs work, 1 hour."),
 ("ai-engineer",3,"Andrej Karpathy deep dive into LLMs like ChatGPT","Andrej Karpathy",120,"Full LLM training pipeline explained."),
 ("ai-engineer",3,"3Blue1Brown but what is a neural network","3Blue1Brown",15,"Visual intuition for neural nets."),
 ("ai-engineer",3,"3Blue1Brown transformers explained visually","3Blue1Brown",20,"How transformers/attention work."),
 ("ai-engineer",3,"Andrej Karpathy let's build GPT from scratch","Andrej Karpathy",90,"Code a GPT."),
 ("ai-engineer",3,"RAG from scratch full course freeCodeCamp","freeCodeCamp",90,"Retrieval-augmented generation."),
 ("ai-engineer",3,"vector databases embeddings explained","IBM|Fireship|freeCodeCamp|AssemblyAI",5,"Embeddings and vector search."),
 ("ai-engineer",3,"AI agents full course freeCodeCamp","freeCodeCamp",90,"Building agents."),
 ("ai-engineer",3,"model context protocol MCP course freeCodeCamp","freeCodeCamp|Anthropic",30,"MCP servers and clients."),
 ("ai-engineer",3,"Ollama course build local LLM apps freeCodeCamp","freeCodeCamp",60,"Free local models in your apps."),
 ("ai-engineer",3,"LLM evaluation evals tutorial","freeCodeCamp|DeepLearningAI|Hamel|AI Engineer|IBM",10,"Testing LLM apps."),
 ("web-design",4,"Figma tutorial for beginners complete","Figma|freeCodeCamp|Flux|DesignCourse|Kevin Powell|Jesse Showalter",30,"Figma from zero."),
 ("web-design",4,"UI design tutorial for beginners principles","freeCodeCamp|DesignCourse|Sajid|Flux|Kevin Powell|Juxtopposed",15,"Core UI principles."),
 ("web-design",4,"UI UX design full course freeCodeCamp","freeCodeCamp",120,"Full UX/UI course."),
 ("web-design",4,"typography for web design","Flux|DesignCourse|Kevin Powell|Juxtopposed|Sajid|freeCodeCamp|Femke",8,"Type for screens."),
 ("web-design",4,"color theory for UI design","Flux|DesignCourse|Juxtopposed|Sajid|Kevin Powell|Malewicz|freeCodeCamp",8,"Building palettes."),
 ("web-design",4,"design system in Figma tutorial","Figma|Flux|DesignCourse|Sajid|freeCodeCamp|Jesse Showalter|Malewicz",15,"Tokens, components, variants."),
 ("web-design",4,"web design portfolio case study tips","Flux|DesignCourse|Jesse Showalter|Femke|Sajid|Tim Gabe|Malewicz",8,"Presenting your work."),
]


def minutes(length):
    parts = [int(p) for p in length.split(":")] if length else [0]
    while len(parts) < 3: parts.insert(0, 0)
    return parts[0] * 60 + parts[1] + parts[2] / 60


def pick_video(q):
    track, phase, query, hints, min_min, why = q
    hints_l = [h.lower() for h in hints.split("|")]
    res = search(query, limit=12)
    ok = [r for r in res if any(h in r["channel"].lower() for h in hints_l) and minutes(r["length"]) >= min_min]
    choice = ok[0] if ok else None
    log = f"{query!r}: {len(res)} results -> " + (f"{choice['channel']} | {choice['title']} ({choice['length']})" if choice else "NO MATCH " + str([(r['channel'], r['title'][:50]) for r in res[:5]]))
    if not choice: return None, log
    code, meta = oembed(video_id=choice["videoId"])
    if code not in (200, 401): return None, log + f" [oembed {code}]"
    vid = choice["videoId"]
    return {"track": track, "phase": phase, "category": "video", "title": choice["title"], "provider": choice["channel"],
            "url": f"https://www.youtube.com/watch?v={vid}", "videoId": vid,
            "embedUrl": f"https://www.youtube-nocookie.com/embed/{vid}", "embeddable": code == 200,
            "thumbnail": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "length": choice["length"],
            "views": choice["views"], "published": choice["published"], "why": why, "cost": "free",
            "status": "ok", "checked": TODAY}, log


def check_item(w):
    track, phase, cat, title, url, prov, why, note = w
    rec = check_web(url)
    final = rec.get("finalUrl") if rec.get("status") == "ok" else None
    return {"track": track, "phase": phase, "category": cat, "title": title, "url": final or url, "provider": prov, "why": why,
            "cost": "free-tier" if note == "free tier" else "free", "status": rec.get("status"),
            "httpStatus": rec.get("httpStatus"), "finalUrl": rec.get("finalUrl"), "frameable": rec.get("frameable"),
            "checked": TODAY}


def main():
    with ThreadPoolExecutor(12) as ex:
        web = list(ex.map(check_item, WEB))
        vids = list(ex.map(pick_video, YT))
    log = [l for _, l in vids]
    items = web + [v for v, _ in vids if v]
    lib = {"generated": TODAY, "phases": PHASES,
           "note": "Every item is free (or a free tier). YouTube items carry embedUrl for in-app playback; web items with frameable=false open in a Tauri webview window instead of an iframe.",
           "items": sorted(items, key=lambda i: (i["phase"], i["category"] != "course", i["title"]))}
    json.dump(lib, open("library.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
    open("library-build-log.txt", "w", encoding="utf8").write("\n".join(log))
    print("\n".join(log)); print()
    for i in web:
        if i["status"] != "ok": print("WEB PROBLEM", i["status"], i["httpStatus"], i["url"])
        elif i["finalUrl"]: print("redirect", i["url"], "->", i["finalUrl"])
    print(len(web), "web,", sum(1 for v, _ in vids if v), "/", len(YT), "videos")


if __name__ == "__main__":
    main()
