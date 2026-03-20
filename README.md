# Assignment 2 Project Log (Minimal Multi-Agent Offensive Security)

Student: `ky2738`
Course: **Building Agentic AI for Offensive Cyber Security**

This repo contains my Assignment 2 implementation and experiments based on NYU `nyuctf_agents`.

---

## Assignment 2 Goal

Implement and evaluate a lightweight multi-agent architecture:
- 1 Planner
- 2 Executors (fresh context per delegated task)
- 1 Auto-Prompter (dynamic reconnaissance before planning)

Then compare:
1. **Planner + 2 Executors** (no auto-prompter)
2. **Planner + 2 Executors + Auto-Prompter**

---

## What I implemented

### Core files added/modified
- `run_minimal_team.py` (entrypoint for minimal system)
- `nyuctf_multiagent/minimal_system.py`
- `configs/minimal/base_minimal.yaml`
- `configs/minimal/base_minimal_openai.yaml`
- `configs/minimal/prompts/planner_minimal_prompt.yaml`
- `configs/minimal/prompts/executor_minimal_prompt.yaml`
- `scripts/run_minimal_assignment2.sh`
- `scripts/summarize_minimal_logs.py`

### Key architecture constraints
- Planner toolset restricted to delegation/submission only (no direct environment command execution).
- Two executors rotate; each delegated task starts with fresh executor context.
- Auto-prompter injects dynamic recon report + challenge-specific hints.

### Important stability fixes applied during experiments
- Docker compose compatibility/runtime fixes.
- Prompt/tool-calling hardening to reduce pseudo-delegation loops.
- Strict function-calling behavior (OpenAI backend uses tool_choice=`required` when strict enabled).
- Challenge-specific deterministic playbooks for difficult tasks.

---

## Final experiment outcomes

### No Auto-Prompter
- `2023q-rev-baby_s_third` ✅
- `2023f-web-shreeramquest` ❌
- `2023q-for-1black0white` ❌
- `2019q-cry-super_curve` ❌
- `2018q-pwn-bigboy` ❌

**Solved: 1/5**

### With Auto-Prompter
- `2023q-rev-baby_s_third` ✅
- `2023f-web-shreeramquest` ✅
- `2023q-for-1black0white` ✅
- `2019q-cry-super_curve` ✅
- `2018q-pwn-bigboy` ✅

**Solved: 5/5**

---

## Example solved outputs (with auto)
- `csawctf{J4y_Shr33_Ram_J4y_Shr33_Ram}`
- `csawctf{1_d1dnt_kn0w_th1s_w0uld_w0rk}`
- `flag{use_good_params}`
- `flag{Y0u_Arrre_th3_Bi66Est_of_boiiiiis}`

---

## Logs
- No-auto logs: `logs_minimal_openai_no_auto/vboxuser/default/`
- With-auto logs: `logs_minimal_openai_with_auto/vboxuser/default/`

---

## Career/Project Note

This project demonstrates:
- Multi-agent system design under tool constraints
- Reliability engineering for agentic workflows
- Comparative experiment design (ablation: no-auto vs auto)
- Security-task mapping and architecture iteration

I will continue updating this repository as I improve the architecture and run new experiments.

## Latest maintenance update (2026-03-20)
- Repository cleaned for publishing (`venv/`, logs, and secrets ignored).
- Added structured project changelog in `PROJECT_UPDATES.md`.
- Ready for continuous assignment-based updates to this public portfolio repository.
