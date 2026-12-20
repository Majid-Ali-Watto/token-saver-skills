#!/bin/sh
# Checks the plugin: valid manifests that agree on the version, and every skill with a front matter whose name
# matches its folder and that has a description. Needs only sh, sed, grep and python3 (for JSON).
set -eu
cd "$(dirname "$0")/.."
fail=0

for f in .claude-plugin/plugin.json .claude-plugin/marketplace.json hooks/hooks.json; do
    python3 -c 'import json, sys; json.load(open(sys.argv[1]))' "$f" || { echo "invalid JSON: $f"; fail=1; }
done
v_plugin=$(python3 -c 'import json; print(json.load(open(".claude-plugin/plugin.json"))["version"])')
v_market=$(python3 -c 'import json; print(json.load(open(".claude-plugin/marketplace.json"))["plugins"][0]["version"])')
[ "$v_plugin" = "$v_market" ] || { echo "version differs: plugin.json $v_plugin, marketplace.json $v_market"; fail=1; }

count=0
for dir in skills/*/; do
    skill=$(basename "$dir")
    file="$dir/SKILL.md"
    count=$((count + 1))
    [ -f "$file" ] || { echo "$skill: no SKILL.md"; fail=1; continue; }
    [ "$(head -n 1 "$file")" = "---" ] || { echo "$skill: SKILL.md does not start with front matter"; fail=1; continue; }
    front=$(sed -n '2,/^---$/p' "$file")
    name=$(printf '%s\n' "$front" | sed -n 's/^name: *//p')
    [ "$name" = "$skill" ] || { echo "$skill: name is '$name', expected '$skill'"; fail=1; }
    printf '%s\n' "$front" | grep -q '^description:' || { echo "$skill: no description"; fail=1; }
    grep -q "\`$skill\`" README.md || { echo "$skill: not listed in README.md"; fail=1; }
    # Token budget: the description is always in context, the body whenever the skill loads (~4 chars a token).
    desc=$(printf '%s\n' "$front" | sed -n '/^description:/,/^[a-z_-]*:/p' | grep -v -e '^description:' -e '^---$' | tr -s ' \n' ' ')
    [ "${#desc}" -le 220 ] || { echo "$skill: description is ${#desc} chars, max 220"; fail=1; }
    body=$(awk 'c>=2; /^---$/{c++}' "$file" | wc -c)
    [ "$body" -le 4000 ] || { echo "$skill: body is $body chars, max 4000 (move details to a file in the skill folder)"; fail=1; }
done

rules=$(wc -c < hooks/session-rules.md)
[ "$rules" -le 1200 ] || { echo "hooks/session-rules.md is $rules chars, max 1200 (it is added to every session)"; fail=1; }

[ "$fail" -eq 0 ] && echo "ok: $count skills, version $v_plugin"
exit "$fail"
