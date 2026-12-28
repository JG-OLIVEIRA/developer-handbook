"""Shows what each link really is, so it can be compared with its entry.

Usage: python check_links.py URL_OR_FILE [...]

FILE#Track checks only the links of that track, e.g. "CONTENT.md#Java".
"""
import html
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HEADERS = {"User-Agent": "Mozilla/5.0", "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8"}


def clean(text):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", text)).split())


def first(pattern, text):
    match = re.search(pattern, text, re.S | re.I)
    return clean(match[1]) if match else "?"


def youtube(page):
    match = re.search(r'"videoDetails":(\{.*?"shortDescription":"(?:\\.|[^"\\])*")', page, re.S)
    if not match:
        return None
    video = json.loads(match[1] + "}")
    minutes, seconds = divmod(int(video.get("lengthSeconds", 0)), 60)
    return [
        f"title: {video['title']}",
        f"channel: {first(r'"ownerChannelName":"(.*?)"', page)}"
        f" | date: {first(r'"publishDate":"(.*?)"', page)[:10]} | length: {minutes}m{seconds:02d}s",
        f"description: {' '.join(video['shortDescription'].split())[:600]}",
    ]


def article(page):
    body = re.sub(r"<(script|style)\b.*?</\1>", "", page, flags=re.S | re.I)
    headings = [clean(h) for h in re.findall(r"<h[1-3]\b[^>]*>(.*?)</h[1-3]>", body, re.S | re.I)]
    title = first(r"<title[^>]*>(.*?)</title>", page)
    if title == "?" and not headings:
        return None
    return [
        f"title: {title}",
        f"lang: {first(r'<html[^>]*\blang=.?([\w-]+)', page)}",
        f"headings: {' | '.join(h for h in headings if h)[:600]}",
    ]


def check(url):
    try:
        request = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(request, timeout=20) as response:
            status, final = response.status, response.url
            page = response.read(5_000_000).decode("utf-8", "replace")
    except Exception as error:
        return False, f"CHECK {url}\n  error: {error}"
    is_video = re.search(r"youtube\.com/watch|youtu\.be/", url)
    lines = youtube(page) if is_video else article(page)
    ok = status == 200 and lines is not None
    lines = lines or ["no readable content (removed, blocked or not HTML)"]
    if final != url:
        lines.append(f"redirected to: {final}")
    return ok, "\n  ".join([f"{'OK' if ok else 'CHECK'} {status} {url}", *lines])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    urls = []
    for arg in sys.argv[1:]:
        if arg.startswith("http"):
            urls.append(arg)
        else:
            name, _, track = arg.partition("#")
            text = Path(name).read_text(encoding="utf-8")
            if track:
                match = re.search(rf"^## {re.escape(track)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
                text = match[1] if match else sys.exit(f"track not found: {track}")
            urls += re.findall(r"\]\((https?://[^)\s]+)\)", text)
    if not urls:
        sys.exit(__doc__)
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check, dict.fromkeys(urls)))
    print("\n\n".join(text for _, text in results))
    failed = sum(not ok for ok, _ in results)
    print(f"\n{len(results)} links, {failed} to check")
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
