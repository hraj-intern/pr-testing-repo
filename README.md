# inventory

Small Python inventory library (items, stock movements, bulk pricing). It exists to exercise the
[AI PR review bot](https://github.com/hraj-intern/pr-review-service).

```bash
pip install -e ".[dev]"
pytest -q --cov=inventory
ruff check src tests
```

## AI review

| Workflow | Trigger | What it does |
|---|---|---|
| `.github/workflows/ci.yml` | PRs, pushes to main | ruff + pytest; uploads `coverage.xml` as the `coverage-report` artifact |
| `.github/workflows/ai-review.yml` | PR opened / updated | multi-agent review; one proposal comment + the `ai-review/gate` status |
| `.github/workflows/ai-review-command.yml` | PR comments | `/ai-review help \| publish F1 \| dismiss F2 "why" \| explain F1 \| rerun \| override "why"` |

Repository secrets `GEMINI_KEY_1..3` / `GROQ_KEY_1..3` enable the AI reviewers. Without them the
bot still runs its code-only checks (secrets, injection patterns, ruff, duplication, coverage).
