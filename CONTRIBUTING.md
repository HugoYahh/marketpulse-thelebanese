# Contributing

## Workflow

1. An issue with goal, acceptance criteria, developer and reviewer.
2. A branch from an up-to-date main:
   ```bash
   git switch main && git pull
   git switch -c feature/issue-12-short-description
   ```
3. Small commits, each one meaningful.
4. Before pushing: `./scripts/lint.sh && ./scripts/test.sh`
5. A PR to main with `Closes #12`.
6. A review with at least one technical comment.
7. Merge after approval and green CI, then `git switch main && git pull`.

## Branch names

`feature/issue-N-...`, `fix/issue-N-...`, `docs/issue-N-...`, `ci/issue-N-...`, `chore/issue-N-...`

## Commit messages

`type: description`, imperative mood.
Types: `feat`, `fix`, `test`, `docs`, `ci`, `chore`, `refactor`.
Example: `feat: align three series on common dates`

## Code

- Import from the repository root: `from src.analytics.snapshot import build_snapshot`.
- Tickers and settings live only in `src/config.py`.
- No network calls in tests.