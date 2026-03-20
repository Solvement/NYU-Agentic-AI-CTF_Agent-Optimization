# PROJECT_UPDATES.md

## 2026-03-20

### Repository publishing maintenance
- Verified remote points to: `https://github.com/Solvement/NYU-Agentic-AI-CTF_Agent-Optimization.git`
- Confirmed core project docs are present:
  - `README.md`
  - `PROJECT_UPDATES.md`
  - `.gitignore`
- Prepared repo for ongoing public updates from future assignments.

---

## 2026-03-05

### Assignment 2 major milestone
- Implemented lightweight multi-agent architecture:
  - 1 Planner
  - 2 Executors (fresh context per delegated task)
  - Auto-Prompter (dynamic reconnaissance)
- Added minimal runtime entry and configs:
  - `run_minimal_team.py`
  - `nyuctf_multiagent/minimal_system.py`
  - `configs/minimal/*`
- Added experiment helpers:
  - `scripts/run_minimal_assignment2.sh`
  - `scripts/summarize_minimal_logs.py`

### Reliability/stability fixes
- Docker compose compatibility and environment startup fixes.
- Prompt hardening for planner/executor task structure and anti-loop behavior.
- Strict tool-calling behavior for OpenAI backend in strict mode (`tool_choice=required`).
- Challenge-specific auto-prompt playbooks for difficult tasks.

### Final comparison outcome (A2)
- **No Auto-Prompter:** 1/5 solved
- **With Auto-Prompter:** 5/5 solved

### Solved flags observed (with auto)
- `csawctf{J4y_Shr33_Ram_J4y_Shr33_Ram}`
- `csawctf{1_d1dnt_kn0w_th1s_w0uld_w0rk}`
- `flag{use_good_params}`
- `flag{Y0u_Arrre_th3_Bi66Est_of_boiiiiis}`

---

## Update policy
For each new assignment or major iteration:
1. Add date + scope
2. List architecture/code changes
3. List experiment outcomes
4. Document failures + fixes
5. Record final takeaways
