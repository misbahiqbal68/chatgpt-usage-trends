"""Build the one-slide recommendation (output/slide.html) from results.json, topics.png and slide_text.json."""
import base64
import html
import json
from pathlib import Path

ROOT = Path(__file__).parent
e = html.escape


def main():
    t = json.loads((ROOT / "slide_text.json").read_text(encoding="utf-8"))
    img = base64.b64encode((ROOT / "output" / "topics.png").read_bytes()).decode()
    pts = "".join(f"<li>{e(p)}</li>" for p in t["points"])
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>How people use ChatGPT</title><style>
@page {{ size: 13.333in 7.5in; margin: 0; }}
body {{ margin: 0; width: 13.333in; height: 7.5in; box-sizing: border-box; padding: 0.45in 0.55in; font: 13pt/1.35 Arial, sans-serif; color: #191919; position: relative; }}
.team {{ color: #666; font-size: 10.5pt; text-transform: uppercase; letter-spacing: .05em; margin: 0 0 6px; }}
h1 {{ font: bold 23pt/1.22 Georgia, serif; margin: 0 0 14px; max-width: 12.2in; }}
.row {{ display: flex; gap: 0.35in; align-items: flex-start; }} .row img {{ width: 7.4in; }}
ul {{ margin: 0; padding-left: 18px; }} li {{ margin: 0 0 12px; }}
.do {{ margin-top: 10px; padding: 10px 14px; background: #f4f4f2; border-left: 3px solid #191919; font-weight: bold; }}
.foot {{ position: absolute; bottom: 0.3in; left: 0.55in; right: 0.55in; color: #666; font-size: 9pt; }}
</style></head><body>
<p class="team">For: {e(t['team'])}</p>
<h1>{e(t['headline'])}</h1>
<div class="row"><img src="data:image/png;base64,{img}" alt="Share of ChatGPT messages by topic, July 2024 to September 2026"><div><ul>{pts}</ul>
<div class="do">What to do: {e(t['action'])}</div></div></div>
<p class="foot">Caveat: {e(t['caveat'])} Months are 3-month averages for changes; OpenAI adds small random noise, so moves under 2 points are ignored.<br>
Source: OpenAI Signals v3.0 (2026), CC BY 4.0. Analysis: github.com/misbahiqbal68/chatgpt-usage-trends</p>
</body></html>"""
    (ROOT / "output" / "slide.html").write_text(page, encoding="utf-8")
    print("Wrote output/slide.html")


if __name__ == "__main__":
    main()
