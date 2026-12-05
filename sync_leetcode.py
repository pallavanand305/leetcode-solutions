import os, json, time, re, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent
USERNAME = os.environ.get("LEETCODE_USERNAME", "KhruMSW2fR")
SESSION = os.environ.get("LEETCODE_SESSION", "").strip()
CSRFTOKEN = os.environ.get("LEETCODE_CSRF_TOKEN", "").strip()
LIMIT = int(os.environ.get("LEETCODE_LIMIT", "50"))
OUT = ROOT / "solutions"

EXT = {
    "python3": "py", "python": "py", "pythondata": "py",
    "mysql": "sql", "mssql": "sql", "oraclesql": "sql", "postgresql": "sql",
    "bash": "sh",
    "cpp": "cpp", "c": "c", "java": "java", "csharp": "cs",
    "javascript": "js", "typescript": "ts", "golang": "go", "rust": "rs",
    "kotlin": "kt", "swift": "swift", "ruby": "rb", "scala": "scala", "php": "php",
}

def gql(query, variables, auth=False):
    body = json.dumps({"query": query, "variables": variables}).encode()
    headers = {
        "Content-Type": "application/json",
        "Referer": "https://leetcode.com",
        "User-Agent": "Mozilla/5.0",
        "Origin": "https://leetcode.com",
    }
    if auth:
        if not SESSION:
            raise RuntimeError("LEETCODE_SESSION is required for authenticated requests")
        cookie = f"LEETCODE_SESSION={SESSION}"
        if CSRFTOKEN:
            cookie += f"; csrftoken={CSRFTOKEN}"
            headers["x-csrftoken"] = CSRFTOKEN
        headers["Cookie"] = cookie
    req = urllib.request.Request("https://leetcode.com/graphql", data=body, headers=headers)
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503, 504) and i < 2:
                time.sleep(2 * (i + 1))
                continue
            body = ""
            try: body = e.read().decode()[:300]
            except: pass
            raise RuntimeError(f"HTTP {e.code} {e.reason}: {body}") from e

def rest_get(url):
    headers = {
        "Referer": "https://leetcode.com",
        "User-Agent": "Mozilla/5.0",
        "Cookie": f"LEETCODE_SESSION={SESSION}" + (f"; csrftoken={CSRFTOKEN}" if CSRFTOKEN else ""),
    }
    if CSRFTOKEN:
        headers["x-csrftoken"] = CSRFTOKEN
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())

def safe_slug(s):
    return re.sub(r"[^a-z0-9\-]+", "-", (s or "").lower()).strip("-") or "unknown"

def get_recent_ac():
    q = """query recentAcSubmissions($username: String!, $limit: Int!) {
      recentAcSubmissionList(username: $username, limit: $limit) {
        id title titleSlug timestamp lang
      }
    }"""
    data = gql(q, {"username": USERNAME, "limit": LIMIT})
    return data.get("data", {}).get("recentAcSubmissionList") or []

def get_all_ac_submissions_via_rest(max_pages=50):
    # Requires LEETCODE_SESSION. Paginates /api/submissions/
    out = []
    offset = 0
    last_key = ""
    for _ in range(max_pages):
        url = f"https://leetcode.com/api/submissions/?offset={offset}&limit=20"
        if last_key:
            url += f"&lastkey={urllib.request.quote(last_key)}"
        data = rest_get(url)
        dumps = data.get("submissions_dump") or []
        for s in dumps:
            if str(s.get("status_display")) == "Accepted":
                out.append({
                    "id": str(s.get("id")),
                    "title": s.get("title"),
                    "titleSlug": s.get("title_slug"),
                    "timestamp": str(s.get("timestamp")),
                    "lang": s.get("lang"),
                    "code": s.get("code"),
                })
        if not data.get("has_next"):
            break
        last_key = data.get("last_key") or ""
        offset += 20
        time.sleep(0.3)
    return out

def get_question_meta(slug, cache):
    if slug in cache:
        return cache[slug]
    q = """query q($titleSlug: String!) {
      question(titleSlug: $titleSlug) { questionFrontendId title difficulty }
    }"""
    data = gql(q, {"titleSlug": slug})
    meta = (data.get("data") or {}).get("question") or {}
    out = {
        "id": str(meta.get("questionFrontendId") or "0"),
        "title": meta.get("title") or slug,
        "difficulty": meta.get("difficulty") or "Unknown",
    }
    cache[slug] = out
    return out

def get_submission_details(submission_id):
    q = """query submissionDetails($submissionId: Int!) {
      submissionDetails(submissionId: $submissionId) {
        code lang { name verboseName } question { titleSlug questionFrontendId title }
      }
    }"""
    data = gql(q, {"submissionId": int(submission_id)}, auth=True)
    return (data.get("data") or {}).get("submissionDetails")

def load_index():
    p = ROOT / "sync_index.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"seen_submission_ids": [], "problems": {}}

def save_index(index):
    index["seen_submission_ids"] = index.get("seen_submission_ids", [])[-10000:]
    (ROOT / "sync_index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def write_solution(meta, lang, code, timestamp):
    lang_dir = safe_slug(lang)
    ext = EXT.get(lang, "txt")
    num = str(meta["id"]).zfill(4)
    slug = safe_slug(meta.get("slug") or "problem")
    folder = OUT / lang_dir
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{num}-{slug}.{ext}"
    if ext == "py":
        header = f"# {meta['id']}. {meta['title']} ({meta['difficulty']})\n# https://leetcode.com/problems/{slug}/\n\n"
    elif ext in ("js", "ts", "java", "cpp", "c", "cs", "go", "rs", "kt", "swift", "scala", "php"):
        header = f"// {meta['id']}. {meta['title']} ({meta['difficulty']})\n// https://leetcode.com/problems/{slug}/\n\n"
    elif ext in ("sql",):
        header = f"-- {meta['id']}. {meta['title']} ({meta['difficulty']})\n-- https://leetcode.com/problems/{slug}/\n\n"
    elif ext == "sh":
        header = f"# {meta['id']}. {meta['title']} ({meta['difficulty']})\n# https://leetcode.com/problems/{slug}/\n\n"
    else:
        header = f"{meta['id']}. {meta['title']} ({meta['difficulty']})\nhttps://leetcode.com/problems/{slug}/\n\n"
    content = header + (code or "").rstrip() + "\n"
    existed = path.exists()
    old = path.read_text(encoding="utf-8") if existed else None
    if old == content:
        return path, False
    path.write_text(content, encoding="utf-8")
    return path, True

def update_readme(index):
    problems = index.get("problems", {})
    rows = list(problems.values())
    def sort_key(p):
        try: return (int(p.get("id", "0")), p.get("lang",""))
        except: return (10**9, p.get("lang",""))
    rows.sort(key=sort_key)
    by_lang, by_diff = {}, {}
    for p in rows:
        by_lang[p.get("lang","unknown")] = by_lang.get(p.get("lang","unknown"), 0) + 1
        by_diff[p.get("difficulty","Unknown")] = by_diff.get(p.get("difficulty","Unknown"), 0) + 1
    lines = []
    lines += [f"# LeetCode Solutions", ""]
    lines += [f"Auto-synced solutions for [@{USERNAME}](https://leetcode.com/u/{USERNAME}/).", ""]
    lines += [f"- Synced problems: **{len(rows)}**"]
    if by_diff:
        parts = [f"{k}: {by_diff[k]}" for k in ["Easy","Medium","Hard"] if k in by_diff]
        parts += [f"{k}: {v}" for k,v in by_diff.items() if k not in ["Easy","Medium","Hard"]]
        lines.append("- Difficulty: " + ", ".join(parts))
    if by_lang:
        lines.append("- Languages: " + ", ".join(f"{k}: {v}" for k,v in sorted(by_lang.items())))
    lines += ["",
              "> Updated daily by GitHub Actions (`sync_leetcode.py`).",
              "",
              "## Setup",
              "",
              "1. Push this repo to GitHub.",
              "2. In GitHub repo settings, add Actions secret `LEETCODE_SESSION` (your LeetCode `LEETCODE_SESSION` cookie value).",
              "3. Optional: add `LEETCODE_CSRF_TOKEN` secret.",
              "4. Run the **Sync LeetCode Solutions** workflow manually once, or wait for the daily schedule.",
              "",
              "## Solutions", "", "| # | Title | Difficulty | Language | File |", "|---|-------|------------|----------|------|"]
    for p in rows:
        num = p.get("id","")
        title = p.get("title","")
        slug = p.get("slug","")
        link = f"https://leetcode.com/problems/{slug}/" if slug else ""
        title_cell = f"[{title}]({link})" if link else title
        rel = (p.get("file") or "").replace("\\","/")
        file_cell = f"[{os.path.basename(rel)}]({rel})" if rel else ""
        lines.append(f"| {num} | {title_cell} | {p.get('difficulty','')} | {p.get('lang','')} | {file_cell} |")
    lines.append("")
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")

def upsert_submission(index, seen, meta_cache, sub, has_code=False):
    sid = str(sub.get("id"))
    slug = sub.get("titleSlug")
    lang = (sub.get("lang") or "unknown").lower()
    ts = sub.get("timestamp")
    if not slug:
        return False
    key = f"{slug}::{lang}"
    problems = index.setdefault("problems", {})
    if sid in seen and key in problems and problems[key].get("file"):
        return False
    try:
        meta = get_question_meta(slug, meta_cache)
    except Exception as e:
        print(f"WARN meta fetch failed for {slug}: {e}")
        meta = {"id": "0", "title": sub.get("title") or slug, "difficulty": "Unknown"}
    meta["slug"] = slug

    code = sub.get("code")
    if not code and SESSION and not has_code:
        try:
            details = get_submission_details(sid)
            if details and details.get("code"):
                code = details["code"]
                lang_obj = details.get("lang") or {}
                lang = (lang_obj.get("name") or lang).lower()
        except Exception as e:
            print(f"WARN details fetch failed for {sid} ({slug}): {e}")

    if code:
        path, changed = write_solution(meta, lang, code, ts)
        rel = path.relative_to(ROOT).as_posix()
        problems[key] = {
            "id": meta["id"], "title": meta["title"], "slug": slug,
            "difficulty": meta["difficulty"], "lang": lang, "file": rel,
            "last_submission_id": sid, "last_timestamp": ts,
        }
        if changed:
            print(f"SYNCED {meta['id']}. {meta['title']} [{lang}] -> {rel}")
        seen.add(sid)
        return changed
    else:
        if key not in problems:
            problems[key] = {
                "id": meta["id"], "title": meta["title"], "slug": slug,
                "difficulty": meta["difficulty"], "lang": lang, "file": "",
                "last_submission_id": sid, "last_timestamp": ts,
                "note": "code unavailable (set LEETCODE_SESSION to fetch)"
            }
            print(f"RECORDED (no code): {meta['id']}. {meta['title']} [{lang}]")
        seen.add(sid)
        return False

def main():
    print(f"Syncing LeetCode solutions for {USERNAME} (limit={LIMIT})")
    index = load_index()
    seen = set(index.get("seen_submission_ids", []))
    meta_cache = {}
    new_count = 0

    subs = []
    # Prefer authenticated REST history when session is available (can backfill more)
    if SESSION:
        try:
            print("Fetching accepted submissions via authenticated REST API...")
            subs = get_all_ac_submissions_via_rest(max_pages=max(1, (LIMIT + 19)//20))
            print(f"Fetched {len(subs)} accepted submissions from REST API")
        except Exception as e:
            print(f"WARN REST submissions fetch failed, falling back to recentAcSubmissionList: {e}")
            subs = []
    if not subs:
        try:
            subs = get_recent_ac()
            print(f"Fetched {len(subs)} recent accepted submissions (public)")
        except Exception as e:
            print(f"ERROR fetching recent AC submissions: {e}")
            sys.exit(1)

    # oldest first so newest wins on same problem/lang
    for sub in reversed(subs):
        changed = upsert_submission(index, seen, meta_cache, sub, has_code=bool(sub.get("code")))
        if changed:
            new_count += 1
        time.sleep(0.15)

    index["seen_submission_ids"] = list(seen)
    save_index(index)
    update_readme(index)
    print(f"Done. New/updated files: {new_count}. Total tracked problems: {len(index.get('problems', {}))}")
    if not SESSION:
        print("NOTE: LEETCODE_SESSION not set; only metadata was recorded. Add the secret to sync code.")

if __name__ == "__main__":
    main()
