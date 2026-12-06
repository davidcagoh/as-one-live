# Public Release Checklist

Run from the repository root after the worktree is clean.

## 1. Recoverability

Create a bundle containing every local ref before rewriting history:

```bash
git bundle create ../as-one-live-prepublic.bundle --all
git bundle verify ../as-one-live-prepublic.bundle
```

Keep the bundle outside the public repository until the release is
verified.

## 2. Secret and PII Scans

Install `gitleaks` and scan all reachable history:

```bash
brew install gitleaks
gitleaks git --redact --no-banner .
```

The scan must report no findings. The intentional fake key assignment in
`tests/test_run_game.py` must be allowlisted narrowly, never by disabling
the scanner globally.

Also verify that environment files and secrets never entered reachable
history:

```bash
git rev-list --all --objects | awk '{print $2}' | grep -E '(^|/)\.env($|\.)'
git grep -I -n -E 'sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}' $(git rev-list --all)
```

Both commands must produce no output. Review any false positive without
printing or committing the matched value.

Check tracked content for personal contact details:

```bash
git grep -I -l -E '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
```

The intended public maintainer identity is
`105332734+davidcagoh@users.noreply.github.com`. No other personal email
address should remain in commit metadata or tracked content.

## 3. History Hygiene

Confirm the recovery bundle, then rewrite every historical author and
committer email to the GitHub noreply address while preserving commit
messages, ordering, and content changes:

```bash
git filter-repo \
  --email-callback 'return b"105332734+davidcagoh@users.noreply.github.com"' \
  --force
```

Verify the old address is absent from all commit metadata and the commit
count is unchanged.

## 4. Validation

```bash
python3 -m pytest -q
ruff check as_one tests
python3 -m as_one.batch report --help
```

Reproduce at least the Sol self-play and cross-model Markdown reports
from archived raw records.

## 5. Clean Clone

Clone the public repository into a fresh temporary directory with no
local `.env`. Confirm that tests, Ruff, archived-report reproduction,
and documentation links work without hidden local state. Live-provider
commands require credentials and are not expected to run in the clean
clone.

## 6. GitHub

- Repository: `davidcagoh/as-one-live`
- Default branch: `main`
- Visibility: public
- License shown by GitHub: MIT
- Security policy present
- Clone URL and public URL reachable without authentication
