
# LangPorter Demo Script (60 sec)

**Hook (0–10s):**
"Need to move LangSmith data between workspaces? LangPorter makes it one command."

**Show (10–40s):**
```bash
# 1. Check version
langporter --version

# 2. Test connections (with env vars set)
langporter test -v

# 3. Plan migration without writing
langporter run --project demo --since 2025-01-01 --until 2025-09-30 --dry-run
```

**Prove (40–50s):**
Show `pytest -q` passing + GitHub Actions badge.

**Close (50–60s):**
"LangPorter: clean CLI, CI-ready, and recruiter-friendly. Code + docs in repo."
