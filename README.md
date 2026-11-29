# IS Assignment 5 — Intrusion Detection and SIEM Alerts (Wazuh)

Lab: a four-container Docker network (wazuh-manager, web-server, client-workstation, attacker)
used to detect SSH brute force, SQL injection and simulated ransomware with Wazuh.

## Folder structure

```
.
├── README.md              ← this file
├── task.docx              ← original assignment brief (source of truth)
├── docs/                  ← context-maintenance notes (read these first in a new session)
│   ├── CONTEXT.md         ← task summary, deliverables, hard rules for the report
│   ├── PROGRESS.md        ← what is done, what is left, findings so far
│   └── SESSION_SETUP.md   ← how to bring the lab up in a cloud sandbox
├── siem-lab/              ← lab files provided with the assignment (only .env edited, per Task 1)
├── evidence/              ← raw proof captured while doing the lab
│   ├── terminal/          ← command transcripts, numbered in task order
│   ├── configs/           ← agent ossec.conf before/after edits
│   └── screenshots/       ← browser screenshots (alert viewer, Juice Shop)
└── report/                ← THE DELIVERABLE
    ├── 23l-0826_Assignmmet5.tex          ← LaTeX source
    ├── 23l-0826_Assignmmet5.pdf ← compiled report (18 pages)
    ├── figures/           ← cropped screenshots + generated chart
    └── scripts/           ← make_alert_chart.py (builds figures/alert_counts.png)
```

Deliverable: `report/23l-0826_Assignmmet5.pdf`. For context in a new session, start with `docs/PROGRESS.md`.
