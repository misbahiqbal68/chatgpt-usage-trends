# How people's use of ChatGPT changed, 2024 to 2026

OpenAI publishes what share of ChatGPT messages fall into each topic, measured monthly by classifying a sample of 1 million messages from personal accounts. This project charts 27 months of that data, July 2024 to September 2026, separates real trends from noise, and turns the result into a one-slide recommendation for a product team.

![One-slide recommendation](output/slide.png)

## What changed
Changes are measured between the first and last three-month averages. OpenAI adds small random noise for privacy, so moves under 2 points are treated as noise.

| Topic | Jul to Sep 2024 | Jul to Sep 2026 | Change |
|---|---|---|---|
| Writing | 33.6% | 21.2% | −12.4 points |
| Technical help | 12.5% | 4.3% | −8.2 points |
| Multimedia | 2.6% | 8.3% | +5.7 points |
| Self-expression | 4.3% | 9.2% | +4.9 points |
| Other / unknown | 3.6% | 7.5% | +3.9 points |
| Seeking information | 16.6% | 20.1% | +3.5 points |
| Practical guidance | 26.7% | 29.4% | +2.7 points (peaked at 33.1% in April 2026) |
| Work-related (all topics) | 48.9% | 30.7% | −18.2 points |

Practical guidance first edged past writing in March 2025 by 0.2 points, which is within the noise. It has led by more than 2 points every month since April 2025.

## How it was checked
9 tests check that:
- the file covers the 27 months the mission describes
- each month's topics add to about 100%, and work plus non-work adds to exactly 100%
- four chart points match the file
- every claim on the slide follows from the numbers

## Limits
- These are shares, not totals. A topic whose share falls can still grow in messages if overall use grew, and this file has no totals.
- Personal accounts only, so no business or enterprise use.
- The team, headline and recommendation on the slide are drafts for the analyst to replace with their own.

## Run it
Needs Python 3.11 or later.
```
pip install pandas matplotlib pytest
python analysis.py
python make_slide.py   # writes output/slide.html; print it to PDF at 13.333 x 7.5 in
pytest
```

## Credits
Built for the Handshake mission *Chart How People Use ChatGPT Over Time*.
- **Data:** [OpenAI Signals](https://openai.com/signals/data-download/) v3.0 (2026), CC BY 4.0. The mission's trimmed copy of the file is included in `data/`.

Built with help from Claude Code.
