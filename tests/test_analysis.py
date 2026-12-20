import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import analysis  # noqa: E402

R = analysis.analyse()
DF = analysis.load()
BY = {c["topic"]: c for c in R["changes"]}


def test_file_covers_july_2024_to_september_2026():
    assert (R["checks"]["months"], R["checks"]["first"], R["checks"]["last"]) == (27, "2024-07", "2026-09")


def test_topics_add_to_about_100_each_month():
    assert 99.5 <= R["checks"]["topic_sum_min"] and R["checks"]["topic_sum_max"] <= 100.5


def test_work_and_non_work_add_to_100():
    assert R["checks"]["work_sum_min"] == R["checks"]["work_sum_max"] == 100.0


@pytest.mark.parametrize("month,col,value", [("2024-07", "writing_pct", 34.1), ("2026-09", "writing_pct", 21.4),
                                             ("2025-04", "multimedia_pct", 9.4), ("2026-04", "practical_guidance_pct", 33.1)])
def test_chart_points_match_the_file(month, col, value):
    assert DF.loc[month, col] == value


def test_slide_claims():
    assert round(BY["Writing"]["first_3_months_avg"]) >= 33 and round(BY["Writing"]["last_3_months_avg"]) <= 22
    assert BY["Writing"]["change_points"] < -12 and BY["Technical help"]["change_points"] < -8
    for t in ("Seeking information", "Multimedia", "Self-expression"):
        assert BY[t]["change_points"] > analysis.NOISE_POINTS
    assert BY["Work-related"]["first_3_months_avg"] > 48 and BY["Work-related"]["last_3_months_avg"] < 33.4
    assert BY["Practical guidance"]["peak"] == {"month": "2026-04", "value": 33.1}


def test_practical_guidance_lead_is_beyond_noise_from_2025():
    assert R["practical_clear_lead_from"].startswith("2025")
