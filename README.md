# Cloud Security Journey
# sec-tec

Personal DevSecOps and security tooling learning workspace on **CachyOS Linux** (`fish` shell).

## Repository Structure

- `README.md` — Project overview, structure, and current status
- `learning-log.md` — Weekly progress summary, learnings, and pending tasks
- `week01-setup/commands/week01-commands.md` — Commands used during Week 1
- `scripts/` — Python scripts (`sec_headers_check.py`, `find_free_alt.py`)
- `diagrams/` — Architecture and workflow diagrams
- `venv/` — Isolated Python virtual environment (ignored by Git via `.gitignore`)

## Week 1 Status

### Completed
- Set up the `sec-tec` workspace and organized Week 1 commands into `week01-setup/commands/week01-commands.md`
- Created and used a Python virtual environment (`venv`) and installed `requests`
- Built and ran Python scripts (`sec_headers_check.py` and `find_free_alt.py`)
- Updated `learning-log.md` and pushed progress to GitHub

### Remaining / Pending
- **Day 4 (Git Safety & Workflow):** Test `.gitignore` with a dummy secret/env file, clean it up, and review `git status`, `git diff`, and `git log`
- **Day 5 (Workspace Polish & Troubleshooting):** Finalize clean folder layout and document a controlled test/fix in `learning-log.md`
- **Ubuntu VM Setup:** Deferred due to bandwidth limits (~500 KB/s)

## Quick Start (`fish` Shell)

```fish
python -m venv venv
source venv/bin/activate.fish
pip install requests
python scripts/sec_headers_check.py example.com

