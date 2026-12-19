#!/usr/bin/env bash
# Mirror RetailForever/ into the retail AddOns folder (deletions included). No release, no repo.
# The install path comes from wowkb.charstate.DEFAULT_WOW so it lives in one place.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
wow="$(cd "$here/../../tools" && uv run python -c 'from wowkb.charstate import DEFAULT_WOW; print(DEFAULT_WOW)')"
dest="$wow/Interface/AddOns/RetailForever"
[ -d "$wow/Interface/AddOns" ] || { echo "AddOns folder not found: $wow/Interface/AddOns" >&2; exit 1; }
python3 "$here/tool/gen_route.py" --check
if command -v luacheck >/dev/null; then (cd "$here" && luacheck --quiet RetailForever/); fi
rm -rf "$dest"
cp -r "$here/RetailForever" "$dest"
echo "deployed -> $dest  (in game: /reload)"
