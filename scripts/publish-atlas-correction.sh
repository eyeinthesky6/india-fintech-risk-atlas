#!/usr/bin/env bash
set -euo pipefail

repo=eyeinthesky6/india-fintech-risk-atlas
test "$APP_SLUG[bot]" = "$ATLAS_CORRECTION_BOT"
test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$BASE"

git config user.name Jai
git config user.email 95236332+eyeinthesky6@users.noreply.github.com
git add -u
if [ "$RECORD" = UPI-SOURCES ]; then
  title="Add an independently checked UPI source brief"
  description="Separate automated jobs checked this public UPI publication against the original source. The source guide and register contain the same entry."
elif [[ "$BRANCH" == codex/verified-upi-* ]]; then
  title="Update a cited claim in $RECORD from public research"
  description="A scheduled or targeted public-source sweep and separate review checked this single factual change against its cited original."
else
  title="Correct a cited claim in $RECORD"
  description="Separate automated jobs drafted and independently checked this single source-backed correction. The evidence ledger records the assertion and primary-source locator."
fi
git commit -m "docs(content): $title"
head_sha=$(git rev-parse HEAD)
tree=$(git rev-parse 'HEAD^{tree}')
remote=$(git ls-remote origin "refs/heads/$BRANCH" | cut -f1)
if [ -n "$remote" ]; then
  git fetch --no-tags origin "refs/heads/$BRANCH"
  test "$(git rev-parse "$remote^{tree}")" = "$tree"
  test "$(git rev-parse "$remote^")" = "$BASE"
  head_sha=$remote
else
  git -c credential.helper= -c 'credential.helper=!gh auth git-credential' push origin "HEAD:refs/heads/$BRANCH"
fi

pr=$(gh pr list --repo "$repo" --head "$BRANCH" --state all --limit 1 --json number --jq '.[0].number // empty')
if [ -z "$pr" ]; then
  gh pr create --repo "$repo" --base main --head "$BRANCH" --draft \
    --title "$title" --body "$description"
  pr=$(gh pr list --repo "$repo" --head "$BRANCH" --state open --limit 1 --json number --jq '.[0].number')
fi
[[ "$pr" =~ ^[1-9][0-9]*$ ]]
test "$(gh pr view "$pr" --repo "$repo" --json headRefOid --jq .headRefOid)" = "$head_sha"
echo "number=$pr" >> "$GITHUB_OUTPUT"

state=$(gh pr view "$pr" --repo "$repo" --json state --jq .state)
if [ "$state" = MERGED ]; then exit 0; fi
test "$state" = OPEN
if [ "$(gh pr view "$pr" --repo "$repo" --json isDraft --jq .isDraft)" = true ]; then
  if [ "$RECORD" = UPI-SOURCES ]; then
    python3 scripts/atlas-upi-research.py receipt "$BASE" "$head_sha" > "$RUNNER_TEMP/receipt.txt"
  else
    python3 scripts/atlas-correction.py receipt "$BASE" "$head_sha" "$RECORD" > "$RUNNER_TEMP/receipt.txt"
  fi
  gh pr comment "$pr" --repo "$repo" --body-file "$RUNNER_TEMP/receipt.txt"
  gh pr ready "$pr" --repo "$repo"
fi

for attempt in $(seq 1 55); do
  test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$BASE"
  if gh pr checks "$pr" --repo "$repo" --required --json name,bucket > "$RUNNER_TEMP/checks.json"; then
    if jq -e '
      . as $checks |
      any($checks[]; .name == "Content attestation" and .bucket == "pass") and
      any($checks[]; .name == "Site build & link check" and .bucket == "pass") and
      any($checks[]; .name == "Maintainer approval for content and publication changes" and .bucket == "skipping") and
      all($checks[]; .bucket == "pass" or .bucket == "skipping")' "$RUNNER_TEMP/checks.json"; then
      response=$(gh api --method PUT "repos/$repo/pulls/$pr/merge" -f sha="$head_sha" -f merge_method=squash)
      jq -e '.merged == true' <<< "$response" >/dev/null
      exit 0
    fi
  fi
  # Draft and ready-for-review checks can briefly coexist on the same commit.
  sleep 15
done
exit 1
