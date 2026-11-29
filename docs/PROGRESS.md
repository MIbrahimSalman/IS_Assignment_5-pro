# Progress log

Branch: `claude/lucid-turing-2e7205`

## Done (evidence in `evidence/`)
| Step | Status | Evidence |
|---|---|---|
| 1. Agents not enrolled initially | ✅ only agent 000 (server) | `terminal/01_*`, `02_agents_before.txt` |
| 1. `.env` set, agents recreated | ✅ 001 + 002 Active | `terminal/03_*`, `04_agents_after.txt` |
| 2. web-server auth.log localfile | ✅ logcollector "Analyzing file: /var/log/auth.log" | `terminal/05_*`, `configs/web-server_*` |
| 2. client syscheck dir | ✅ after one-line fix (see findings) | `terminal/06_*`, `07_client_fim_fix.txt`, `configs/client-*` |
| 3. Rules reviewed | ✅ read, not yet tuned | `terminal/08_manager_rules.txt` |
| 4A. SSH brute force | ✅ detected | `terminal/09_attackA_ssh_bruteforce.txt` |
| Screenshots | alert viewer baseline, Juice Shop home | `screenshots/01_*`, `02_*` |

Agent IDs: **001 = web-server** (hostname ccf1c832ac9a), **002 = client-workstation** (56dedd0d6aab).
(IDs/hostnames will change if containers are recreated in a new session.)

### Attack A alert summary (from alerts.json)
| Time | Rule | Level | Count | Description |
|---|---|---|---|---|
| 14:55:06 | 5503 | 5 | 4 | PAM: User login failed. |
| 14:55:08 | 5760 | 5 | 18 | sshd: authentication failed. |
| 14:55:12 | 5763 | 10 | 1 | sshd: brute force trying to get access to the system. Authentication failed. |
| 14:55:18 | 5501 | 3 | 1 | PAM: Login session opened. |
| 14:55:18 | 40112 | 12 | 1 | Multiple authentication failures followed by a success. |
| 14:55:18 | 5502 | 3 | 1 | PAM: Login session closed. |
| 14:55:20 | 2502 | 10 | 3 | syslog: User missed the password more than one time |

Hydra found `student:qwerty123`. No separate "sshd: Authentication succeeded" (5715) alert was
observed; the success is reported via 40112 + 5501. Say so honestly in the report.

## Findings to include in the report
1. **Multi-line `<directories>` breaks FIM.** As written in the task (path on its own line) Wazuh
   4.14.10 keeps the newlines/spaces in the path; a test file produced no alert. Putting the path
   on one line (`<directories realtime="yes" check_all="yes">/home/student/Documents/sensitive-files</directories>`)
   fixed it — rule 554 fired for the probe file.
2. **Typo in task:** second check uses `agent-control`; the real binary is `agent_control`
   (`04b_agent_control_typo.txt`).
3. Sandbox-only workarounds (not needed on Docker Desktop) — see `SESSION_SETUP.md`.

## Remaining (in order)
1. Bring lab up (`SESSION_SETUP.md`), confirm both agents **Active**.
2. Note line count of `alerts.json` before each attack so alerts can be attributed per attack.
3. Attack B (SQLi) → transcript `terminal/10_*`, alert summary, viewer screenshot.
4. Attack C (ransomware) → transcript `terminal/11_*`, alert summary, viewer screenshot.
   If 100100/100101 don't fire, tune frequency/timeframe (Task 3), restart manager, rerun; record both runs.
5. `tail` of `alerts.log` excerpts for each attack as text evidence.
6. `docker compose down` (wrap-up) transcript.
7. Write exfiltration answer (concept: agent-side network/process telemetry e.g. auditd or
   Sysmon-for-Linux style syscalls on reads of the folder + outbound connects, localfile to ship
   audit log; manager rules correlating file access by a process with that process opening an
   outbound connection / unusual bytes out; optional active response). Keep brief.
8. Build `report/` (LaTeX), compile, rasterise and inspect every page, fix, deliver `.tex` + `.pdf`.
9. Update this file and commit/push after each milestone.

## Session notes
- Previous session was interrupted several times by a safety classifier on routine
  docker commands; user chose to continue in a fresh session.
