import base64
import io
import textwrap

from matplotlib.figure import Figure


CHART_COUNT = 5


def create_score_chart(ranked_colleges, count=CHART_COUNT):
    """Return a bar chart of the top weighted scores as base64 PNG text, or None if empty."""
    top_colleges = ranked_colleges[:count]
    if not top_colleges:
        return None
    names = [textwrap.fill(college["name"], 30) for college in top_colleges]
    scores = [college["score"] for college in top_colleges]
    positions = list(range(len(top_colleges)))

    # A Figure object (instead of pyplot) keeps each request's chart separate,
    # so no shared figure is left open after the image is saved.
    figure = Figure(figsize=(8, 1.4 + 0.8 * len(top_colleges)))
    axes = figure.subplots()
    bars = axes.barh(positions, scores, color="#174d80")
    axes.set_yticks(positions, labels=names)
    axes.invert_yaxis()
    axes.bar_label(bars, labels=[f"{score:.1f}" for score in scores], padding=4)
    axes.set_xlim(0, 110)
    axes.set_xticks(range(0, 101, 20))
    axes.set_xlabel("Weighted score (0 to 100)")
    noun = "college" if len(top_colleges) == 1 else "colleges"
    axes.set_title(f"Top {len(top_colleges)} {noun} by your weighted score")
    axes.grid(axis="x", linestyle="--", linewidth=0.5, alpha=0.5)
    figure.tight_layout()

    buffer = io.BytesIO()
    figure.savefig(buffer, format="png", dpi=100)
    return base64.b64encode(buffer.getvalue()).decode("ascii")
