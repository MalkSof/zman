#!/bin/sh
# Brings the site built by the "Weekly SEO" workflow. Only copies files, runs
# nothing from the repository, and deletes nothing: /media belongs to others.
set -eu
repo=https://github.com/MalkSof/zman
state=/var/lib/tuhoravale-site
new=$(git ls-remote "$repo" refs/heads/published | cut -f1)
[ -n "$new" ] || exit 0
[ "$new" = "$(cat "$state/last" 2>/dev/null || true)" ] && exit 0
rm -rf "$state/site"
git clone -q --depth 1 -b published "$repo" "$state/site"
[ -s "$state/site/index.html" ]
rm -rf "$state/site/.git" "$state/site/media"
cp -r --no-preserve=mode,ownership "$state/site/." /var/www/tuhoravale/
echo "$new" > "$state/last"
