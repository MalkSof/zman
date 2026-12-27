"""Decides whether a weekly SEO change may be published without a person.

    python scripts/seo_gate.py <base> <head>

Only texts of the site may change: posts in Spanish, the home page and the
log of what was done. Nothing that runs, and nothing about the installer.
Exits with an error that says why when a change is not one of those.
"""
import re, subprocess, sys

ALLOWED = re.compile(r"site/blog/[a-z0-9-]+\.es\.html|site/index\.html|seo/log\.md")
# What would run in a visitor's browser, or replace the install command.
RUNS = re.compile(r"<\s*(script|iframe|object|embed|form|base|link|meta)\b|\bon[a-z]+\s*=|javascript:|data:text|\birm\b|\biex\b|\.exe\b|\.ps1\b", re.I)
MAX_NEW_POSTS = 1


def git(*args):
    return subprocess.run(("git",) + args, check=True, capture_output=True, encoding="utf-8").stdout


def problems(base, head):
    found, posts, logged = [], 0, False
    for line in git("diff", "--no-renames", "--name-status", base, head).splitlines():
        status, path = line.split("\t", 1)
        if not ALLOWED.fullmatch(path):
            found.append("%s may not change here" % path)
        elif status == "D":
            found.append("%s may not be deleted" % path)
        posts += status == "A" and path.startswith("site/blog/")
        logged |= path == "seo/log.md"
    if posts > MAX_NEW_POSTS:
        found.append("%d new posts: one a week at most" % posts)
    if not logged:
        found.append("seo/log.md does not say what was done")
    for line in git("diff", "--no-renames", "-U0", base, head, "--", "site").splitlines():
        if line.startswith("+") and not line.startswith("+++") and RUNS.search(line):
            found.append("not only text: %s" % line[1:120])
    return found


if __name__ == "__main__":
    found = problems(*sys.argv[1:3])
    print("\n".join(found) or "only texts changed")
    sys.exit(bool(found))
