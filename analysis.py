"""How ChatGPT use changed, July 2024 to September 2026, from OpenAI Signals v3.0.

Each value is the percent of that month's messages in a category. OpenAI adds a little random
noise for privacy, so changes are measured between 3-month averages, and moves under 2 points
are treated as noise. Writes output/results.json and output/topics.png.
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent
TOPICS = {
    "writing_pct": "Writing", "practical_guidance_pct": "Practical guidance", "seeking_information_pct": "Seeking information",
    "technical_help_pct": "Technical help", "multimedia_pct": "Multimedia", "self_expression_pct": "Self-expression",
    "other_unknown_pct": "Other / unknown",
}
NOISE_POINTS = 2.0


def load():
    df = pd.read_csv(ROOT / "data" / "chatgpt-use-by-month.csv")
    df["month"] = pd.PeriodIndex(df["month"], freq="M")
    return df.set_index("month")


def checks(df):
    topic_sum = df[list(TOPICS)].sum(axis=1)
    work_sum = df.work_related_pct + df.not_work_related_pct
    return {"months": len(df), "first": str(df.index[0]), "last": str(df.index[-1]),
            "topic_sum_min": float(topic_sum.min()), "topic_sum_max": float(topic_sum.max()),
            "work_sum_min": float(work_sum.min()), "work_sum_max": float(work_sum.max())}


def changes(df):
    start, end = df.head(3).mean(), df.tail(3).mean()
    out = []
    for col in list(TOPICS) + ["work_related_pct"]:
        delta = end[col] - start[col]
        out.append({"topic": TOPICS.get(col, "Work-related"), "column": col,
                    "first_3_months_avg": round(float(start[col]), 2), "last_3_months_avg": round(float(end[col]), 2),
                    "change_points": round(float(delta), 2), "relative_change_pct": round(float(100 * delta / start[col]), 1),
                    "beyond_noise": bool(abs(delta) > NOISE_POINTS),
                    "peak": {"month": str(df[col].idxmax()), "value": float(df[col].max())}})
    return sorted(out, key=lambda r: -abs(r["change_points"]))


def crossing(df, a="practical_guidance_pct", b="writing_pct"):
    """First month from which a stays above b for good."""
    above = df[a] > df[b]
    for i in range(len(df)):
        if above.iloc[i:].all():
            return {"month": str(df.index[i]), a: float(df[a].iloc[i]), b: float(df[b].iloc[i])}
    return None


def chart(df, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, ink2, grey = "#191919", "#666666", "#c4c4c4"
    highlight = {"writing_pct": "#257de0", "practical_guidance_pct": "#f47230", "technical_help_pct": "#00b894"}
    x = df.index.to_timestamp()
    fig, ax = plt.subplots(figsize=(7.2, 3.5), dpi=200)
    for col in TOPICS:
        if col not in highlight:
            ax.plot(x, df[col], color=grey, linewidth=1.0, zorder=1)
    # Label positions are nudged apart where two lines end close together.
    nudge = {"writing_pct": 1.0, "seeking_information_pct": -1.0}
    for col, color in highlight.items():
        ax.plot(x, df[col], color=color, linewidth=2.0, zorder=3)
    for col in list(highlight) + ["seeking_information_pct"]:
        name = "Seeking information" if col == "seeking_information_pct" else TOPICS[col]
        ax.text(x[-1] + pd.Timedelta(days=12), df[col].iloc[-1] + nudge.get(col, 0), f"{name} {df[col].iloc[-1]:.0f}%",
                color=ink if col in highlight else ink2, fontsize=7.5, va="center")
    ax.text(x[-1] + pd.Timedelta(days=12), 8.5, "3 other topics", color=ink2, fontsize=7.5, va="center")
    ax.set_ylim(0, 37)
    ax.set_ylabel("% of messages", fontsize=8, color=ink2)
    ax.grid(axis="y", color="#eeeeee", linewidth=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#cccccc")
    ax.tick_params(colors=ink2, labelsize=7.5, length=0)
    ax.set_xlim(x[0], x[-1] + pd.Timedelta(days=170))
    ax.set_xticks([t for t in pd.date_range(x[0], x[-1], freq="6MS")], [t.strftime("%b %Y") for t in pd.date_range(x[0], x[-1], freq="6MS")])
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def clear_lead(df, a="practical_guidance_pct", b="writing_pct", margin=NOISE_POINTS):
    """First month from which a leads b by more than the noise margin for good."""
    lead = (df[a] - df[b]) > margin
    for i in range(len(df)):
        if lead.iloc[i:].all():
            return str(df.index[i])
    return None


def analyse():
    df = load()
    return {"checks": checks(df), "changes": changes(df), "practical_overtakes_writing": crossing(df),
            "practical_clear_lead_from": clear_lead(df),
            "noise_threshold_points": NOISE_POINTS}


def main():
    r = analyse()
    out = ROOT / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(json.dumps(r, indent=2))
    chart(load(), out / "topics.png")
    print(r["checks"])
    for c in r["changes"]:
        print(f"{c['topic']:<22} {c['first_3_months_avg']:5.1f} -> {c['last_3_months_avg']:5.1f}  ({c['change_points']:+.1f} pts, "
              f"{c['relative_change_pct']:+.0f}%){'' if c['beyond_noise'] else '  [noise]'}  peak {c['peak']['value']} in {c['peak']['month']}")
    print("Practical guidance stays above writing from", r["practical_overtakes_writing"])


if __name__ == "__main__":
    main()
