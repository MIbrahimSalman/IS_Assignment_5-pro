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

## Completed after the handoff (same session)
| Step | Result | Evidence |
|---|---|---|
| 4B. SQL injection | 31103 x9, 31152 (lvl 10), 31122 x18, 31162 (lvl 10) | `terminal/10_*`, `10b_*`, `16_*`, `screenshots/05_*` |
| 4C. Ransomware run 1 (shipped rule) | only 100101 x4; **100100 did not fire** | `terminal/11_*` |
| 3. Rule tuning | 100100: frequency 10/timeframe 60 -> 5/10 (still 0) -> **4/10** | `terminal/12_*`, `configs/manager_local_rules.xml.*` |
| 4C. Ransomware run 3 (tuned) | 100100 x3 (lvl 12) + 100101 x3 (lvl 14) | `terminal/14_*`, `11b_*`, `17_*`, `screenshots/03_*` |
| 4A screenshot | re-ran brute force for a viewer screenshot | `terminal/18_*`, `screenshots/06_*` |
| Wrap-up | `docker compose down` | `terminal/19_*` |
| Exfiltration answer | written (auditd/who-data + connect events + correlation rule) | report section 7 |
| Report | `report/23l-0826_Assignmmet5.tex` -> `.pdf`, 18 pages, 0 errors/warnings/overfull, every page inspected | `report/` |

Why 100100 needed tuning: both rules count 554 events; 100101 (threshold 5, `.locked`) fires
first and the shared count appears to reset, so 100100 only fires once its threshold is below 5.

## Remaining
- Nothing. Title page filled (Fatima Malik, 23L-0826, Information Security, 7H); exfiltration
  question quoted and answered as the final section (8). Rebuild: `cd report && pdflatex 23l-0826_Assignmmet5.tex` x3.
- Chart: `python3 scripts/make_alert_chart.py` (run from `report/`).

## Session notes
- The session was interrupted several times by a safety classifier on routine docker commands;
  the user asked to continue in the same session, and the remaining work was completed.
