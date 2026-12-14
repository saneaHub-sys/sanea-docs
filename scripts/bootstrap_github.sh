#!/usr/bin/env bash
# One-time setup after you create the GitHub account (and optional organization).
# Needs the GitHub CLI: https://cli.github.com  then: gh auth login
#
#   bash scripts/bootstrap_github.sh <owner> [repo-name]
#   owner = your GitHub username or organization, e.g. sanea-eg
set -euo pipefail
OWNER=${1:?usage: bootstrap_github.sh <owner> [repo]}
REPO=${2:-sanea-docs}
cd "$(dirname "$0")/.."

gh auth status >/dev/null
[ -d .git ] || { git init -b main && git add -A && git commit -qm "SANEA docs rev-000 baseline"; }

gh repo create "$OWNER/$REPO" --private --source=. --remote=origin --push \
  --description "SANEA | صانع: business, product and curriculum documents"

# Labels
for l in "revision:FE7C15" "decision:022D6D" "mvp:D93F0B" "content:0E8A16" "srs:5319E7" "brand:FBCA04"; do
  gh label create "${l%%:*}" --color "${l##*:}" --repo "$OWNER/$REPO" --force >/dev/null
done

# Milestones for the December delivery
for m in "MVP platform|2026-12-31" "MVP content|2026-12-31" "Holiday programs live|2027-01-23" "Round 1|2027-02-06"; do
  gh api -X POST "repos/$OWNER/$REPO/milestones" -f title="${m%%|*}" -f due_on="${m##*|}T21:59:00Z" >/dev/null || true
done

# Let the workflow push the changelog stamp and create releases
gh api -X PUT "repos/$OWNER/$REPO/actions/permissions/workflow" \
  -f default_workflow_permissions=write -F can_approve_pull_request_reviews=false >/dev/null || true

# Protect main: changes only through pull requests that pass "Docs check"
gh api -X PUT "repos/$OWNER/$REPO/branches/main/protection" --input - >/dev/null <<JSON || echo "Branch protection needs a paid plan for private repos; skipped."
{
  "required_status_checks": {"strict": true, "contexts": ["check"]},
  "enforce_admins": false,
  "required_pull_request_reviews": {"required_approving_review_count": 0},
  "restrictions": null
}
JSON

echo "Done: https://github.com/$OWNER/$REPO"
