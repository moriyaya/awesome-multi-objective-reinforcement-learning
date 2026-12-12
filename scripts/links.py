"""Check local references and look for removed sources. No external dependencies."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def check(url):
    request = urllib.request.Request(url, headers={"User-Agent": "MORL-Reading-List/1.0 (bibliography link check)"})
    try:
        with urllib.request.urlopen(request, timeout=22) as response:
            if b"Verifying your browser" in response.read(12000):
                return "warning", "browser check"
    except urllib.error.HTTPError as exc:
        return ("error" if exc.code in {404, 410} else "warning"), str(exc)
    except (OSError, ValueError) as exc:
        return "warning", str(exc)
    return "ok", ""


def main():
    urls = set()
    failures = 0
    for path in ROOT.glob("*.md"):
        raw = path.read_text(encoding="utf-8")
        for ref in re.findall(r'(?:\]\(|src=")([^)"\s]+)', raw):
            if ref.startswith("https://"):
                urls.add(ref)
                continue
            if ref == "../../issues/new/choose":
                continue
            name, _, anchor = ref.partition("#")
            target = ROOT / name if name else path
            if not target.is_file() or ROOT not in target.resolve().parents:
                print(f"Missing file in {path.name} — {ref}")
                failures += 1
            elif anchor:
                body = target.read_text(encoding="utf-8")
                ids = re.findall(r'<a name="(.*?)"', body)
                ids += [s.lower().replace(" ", "-") for s in re.findall(r"^#+ (.+)$", body, re.M)]
                if anchor not in ids:
                    print(f"Missing anchor in {path.name} — {ref}")
                    failures += 1
    if failures:
        sys.exit(f"{failures} broken local links")
    print(f"Local links OK. Found {len(urls)} external URLs.")
    if "--local" in sys.argv:
        return
    warnings = 0
    with ThreadPoolExecutor(max_workers=4) as pool:
        urls = sorted(urls)
        for url, (level, message) in zip(urls, pool.map(check, urls)):
            if level != "ok":
                print(f"::{level}::{message} — {url}", flush=True)
                failures += level == "error"
                warnings += level == "warning"
    print(f"{len(urls) - failures - warnings} reachable, {warnings} require review, {failures} missing")
    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
