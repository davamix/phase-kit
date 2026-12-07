#!/usr/bin/env bash
# Waits for every GitHub Actions run of one commit, and prints each run's result, then "CI exit=<code>".
#
#   bash wait_ci.sh [<commit>]        (default: HEAD)
#
# It waits on the commit's SHA, not on the pull request: right after a push, `gh pr checks` can still show the previous
# commit's finished run, a false green, and before the new run registers it reports "no checks", which `--watch` also
# treats as done. CI runs on pull requests and on pushes to main, so a push to a branch with no pull request starts no
# run: the wait gives up after 10 minutes without one. Exit codes: 0 every run passed, 2 no run, otherwise a failure.
# The script lives in a file because a skill's text has its positional parameters replaced when the skill loads.

sha=$(git rev-parse "${1:-HEAD}") || exit 2
short=${sha:0:7}
ids=""
for _ in $(seq 60); do
    ids=$(gh run list --commit "$sha" --json databaseId -q '.[].databaseId' 2> /dev/null)
    [ -n "$ids" ] && break
    sleep 10
done
if [ -z "$ids" ]; then
    echo "no CI run for $short after 10 minutes: is a pull request open for this branch, and does CI run on it?"
    echo "CI exit=2"
    exit 2
fi
# Other workflows of the same push can register a little later.
sleep 15
ids=$(gh run list --commit "$sha" --json databaseId -q '.[].databaseId')
rc=0
for id in $ids; do
    name=$(gh run view "$id" --json workflowName -q .workflowName 2> /dev/null)
    gh run watch "$id" --exit-status --interval 20 > /dev/null 2>&1
    result=$?
    echo "run $id ($name) for $short: exit=$result"
    [ "$result" -ne 0 ] && rc=$result
done
[ "$rc" -ne 0 ] && echo "see why with: gh run view <run> --log-failed"
echo "CI exit=$rc"
exit "$rc"
