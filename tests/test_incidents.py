import csv
import json
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from build_incidents import OUT, RAW

pytestmark = pytest.mark.skipif(not (RAW.exists() and OUT.exists()), reason="public file not downloaded")


@pytest.fixture(scope="module")
def raw():
    return pd.read_csv(RAW, dtype=str, keep_default_na=False)


@pytest.fixture(scope="module")
def table():
    return pd.read_csv(OUT)


def test_one_row_per_incident(raw, table):
    assert table["incident_id"].is_unique and set(table["incident_id"]) == set(raw["number"])


def test_missed_flag_agrees_with_an_independent_count(raw, table):
    """Without any sorting: an incident is late if one of its rows says so."""
    late = set(raw.loc[raw["made_sla"] == "false", "number"])
    assert abs(len(late) - table["missed_deadline"].sum()) <= 1


def test_no_negative_duration(table):
    assert (table["hours_to_resolve"].dropna() >= 0).all()


def test_mass_closure_is_kept_and_marked(table):
    assert table["mass_closure"].sum() == 3112


def test_results_are_current():
    from analyse import run
    assert json.loads(json.dumps(run())) == json.loads((ROOT / "results" / "results.json").read_text())


def test_expected_answers_are_current():
    from expected_answers import questions
    rows = list(csv.reader(open(ROOT / "quicksight" / "expected_answers.csv")))[1:]
    assert [tuple(r) for r in rows] == questions() and len(rows) == 20


def test_every_field_is_described(table):
    fields = [r["field"] for r in csv.DictReader(open(ROOT / "quicksight" / "fields.csv"))]
    assert fields == list(table.columns)
