"""Alert counts per rule for each attack, taken from evidence/terminal/*_alert_summary.txt."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROCESS, ALERT, NEUTRAL = "#1F3A5F", "#B0303C", "#5B6472"
data = {
    "Attack A: SSH brute force": [("5760 sshd: authentication failed", 5, 18), ("5503 PAM: user login failed", 5, 4),
        ("2502 user missed password >1 time", 10, 3), ("5763 sshd: brute force", 10, 1),
        ("40112 failures followed by success", 12, 1), ("5501 PAM: session opened", 3, 1), ("5502 PAM: session closed", 3, 1)],
    "Attack B: SQL injection": [("31171 SQL injection attempt", 6, 20), ("31122 web server 500 error", 5, 18),
        ("31106 web attack returned 200", 6, 14), ("31103 SQL injection attempt", 7, 9),
        ("31164 SQL injection attempt", 6, 1), ("31152 multiple SQLi, same source IP", 10, 1),
        ("31162 multiple 500 errors", 10, 1)],
    "Attack C: ransomware (tuned rule)": [("554 file added", 5, 12), ("550 checksum changed", 7, 7),
        ("553 file deleted", 7, 3), ("100100 ransomware-like burst", 12, 3), ("100101 detonation confirmed", 14, 3)],
}
plt.rcParams.update({"font.size": 10, "font.family": "DejaVu Sans"})
fig, axes = plt.subplots(3, 1, figsize=(7.2, 8.2), gridspec_kw={"height_ratios": [7, 7, 5]})
for ax, (title, rows) in zip(axes, data.items()):
    rows = rows[::-1]
    labels = [r[0] for r in rows]; counts = [r[2] for r in rows]
    hi = [r[1] >= 10 for r in rows]
    bars = ax.barh(labels, counts, color=[ALERT if h else PROCESS for h in hi],
                   hatch=None, edgecolor="white")
    for b, h, r in zip(bars, hi, rows):
        if h: b.set_hatch("//")
        ax.text(b.get_width() + 0.3, b.get_y() + b.get_height() / 2,
                f"{r[2]}  (lvl {r[1]})", va="center", fontsize=9,
                color=ALERT if h else NEUTRAL, fontweight="bold" if h else "normal")
    ax.set_title(title, loc="left", fontsize=11, color=PROCESS, fontweight="bold")
    ax.set_xlim(0, max(counts) * 1.3)
    ax.set_xlabel("number of alerts (count)")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(NEUTRAL); ax.spines["bottom"].set_color(NEUTRAL)
    ax.tick_params(colors=NEUTRAL)
fig.tight_layout()
fig.savefig("figures/alert_counts.png", dpi=200, bbox_inches="tight")
