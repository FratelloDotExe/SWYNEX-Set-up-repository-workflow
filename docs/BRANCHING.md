# Branching Workflow

## Branches
- `main`: released code only. Protected. No direct pushes.
- `develop`: integration branch. Features merge here via PR.
- `feature/<name>`: one change per branch, created from `develop`.
- `release/<version>`: release candidate, created from `develop`.

## Flow
1. Branch `feature/<name>` from `develop`.
2. Open a PR into `develop`. CI must pass.
3. When ready to release, branch `release/<version>` from `develop`.
4. Open a PR from `release/<version>` into `main`. CI and 1 review required.
5. After merge, tag `main` (for example `v1.0.0`).

## Naming
- Features: `feature/validator`, `feature/ci-workflow`
- Releases: `release/1.0.0`
- Commits: `type: short description` (`feat:`, `fix:`, `docs:`, `chore:`)

## Assumptions
- Single maintainer, so the "1 review" rule is simulated (see README limitations).
- All data in this repo is synthetic.