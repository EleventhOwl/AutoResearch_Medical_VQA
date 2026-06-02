from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures"


def main() -> None:
    FIGURES.mkdir(exist_ok=True)
    stages = ["Topic", "Literature", "Experiment", "Draft", "Review"]
    effort = [1, 2, 4, 3, 2]

    width, height = 650, 320
    margin_left, margin_bottom, chart_top = 70, 55, 45
    chart_height = height - chart_top - margin_bottom
    bar_width, gap = 72, 34
    max_effort = max(effort)

    bars = []
    labels = []
    for index, (stage, value) in enumerate(zip(stages, effort)):
        x = margin_left + index * (bar_width + gap)
        bar_height = int(chart_height * value / max_effort)
        y = chart_top + chart_height - bar_height
        bars.append(
            f'<rect x="{x}" y="{y}" width="{bar_width}" height="{bar_height}" fill="#4C78A8"/>'
        )
        labels.append(
            f'<text x="{x + bar_width / 2}" y="{height - 22}" text-anchor="middle" '
            f'font-family="Arial" font-size="13">{stage}</text>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect width="100%" height="100%" fill="white"/>
  <text x="{width / 2}" y="24" text-anchor="middle" font-family="Arial" font-size="18" font-weight="700">AutoResearch workflow workload plan</text>
  <line x1="{margin_left}" y1="{chart_top + chart_height}" x2="{width - 45}" y2="{chart_top + chart_height}" stroke="#333"/>
  <line x1="{margin_left}" y1="{chart_top}" x2="{margin_left}" y2="{chart_top + chart_height}" stroke="#333"/>
  <text x="18" y="{chart_top + chart_height / 2}" transform="rotate(-90 18,{chart_top + chart_height / 2})" font-family="Arial" font-size="13">Relative workload</text>
  {chr(10).join(bars)}
  {chr(10).join(labels)}
</svg>
'''
    output = FIGURES / "workflow_workload_plan.svg"
    output.write_text(svg, encoding="utf-8")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
