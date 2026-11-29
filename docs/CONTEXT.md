# Context — what the assignment asks for

Source of truth: `task.docx` (extract text with python `zipfile` + regex on `word/document.xml`;
the network diagram is `word/media/image1.png`).

## Lab tasks (numbering to mirror in the report)
- **0. Setup** — extract lab, `compose.yaml` defines 4 containers. (macOS-only loopback alias step — not needed on Linux.)
- **1. Enroll the agents** — `docker compose up -d`; `agent_control -l` shows only the server;
  set `WAZUH_MANAGER=wazuh-manager` in `siem-lab/.env`; `docker compose up -d` again; both agents Active.
- **2. Configure log collection and file monitoring**
  - web-server: add `<localfile>` syslog `/var/log/auth.log` before the last `</ossec_config>`; restart agent.
  - client-workstation: inside `<syscheck>` add realtime `check_all` directory
    `/home/student/Documents/sensitive-files`; restart agent.
- **3. Study/adjust rules** — `/var/ossec/etc/rules/local_rules.xml` on the manager.
  Rule 100100 (level 12, frequency=10, timeframe=60, if_matched_sid 554) and
  rule 100101 (level 14, frequency=5, timeframe=60, regex `\.locked`). Tune if needed; restart manager.
- **4. Run attacks, watch alerts** — alert viewer at http://127.0.0.20:8080/ or `tail -f /var/ossec/logs/alerts/alerts.log`.
  - A: `/opt/attacks/ssh_bruteforce.sh` (attacker)
  - B: `/opt/attacks/sqli_attack.sh` (attacker); Juice Shop at http://127.0.0.21/
    expected rule 31103, then 31152, plus "Web server 500 error code".
  - C: `/usr/local/bin/detonate_ransomware.sh` (client-workstation)
    expected 550/554 flood, then 100100 and 100101.
- **Wrap-up** — `docker compose down`.

## Deliverables
1. Detailed document with screenshots of every task and the SIEM alerts.
2. Brief conceptual answer: how to detect **data exfiltration** of the sensitive-files folder over the
   network (extra agent config + manager rules). No exact file changes needed.

## Report formatting rules (from task.docx, "STEPS FOR THE DOCUMENT")
- LaTeX, `article` 11pt a4, compile with pdflatex 2–3×, deliver `.tex` + `.pdf`.
- Do not invent or drop content; plain language; define terms on first use.
- Sections mirror task numbering (0, 1, 2, 3, 4A/B/C, Wrap-up, Exfiltration).
- Semantic colour palette defined in preamble (cool steel/blue family suits networking/security),
  one high-saturation accent only, booktabs tables, listings with breaklines, TikZ for the network diagram.
- Every figure captioned (takeaway) + labelled + referenced. TOC if > 3 pages.
- Rasterise every page (`pdftoppm`) and inspect against the checklist before delivering.
- Step 1 of the workflow asks to state back domain/type/structure/missing items in ≤ 6 lines first.
- Student name/ID not supplied → use `\TODO{Name}` placeholders and tell the user.
