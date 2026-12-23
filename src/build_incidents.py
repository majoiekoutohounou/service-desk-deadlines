"""Turn the ServiceNow event log (one row per update) into one row per incident."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "incident_event_log.csv"
OUT = ROOT / "data" / "quicksight" / "incidents.csv"
MASS_CLOSURE = (pd.Timestamp("2016-03-24 18:00"), pd.Timestamp("2016-03-24 20:00"))


def events():
    d = pd.read_csv(RAW, dtype=str, keep_default_na=False)
    for c in ("opened_at", "resolved_at", "closed_at", "sys_updated_at"):
        d[c] = pd.to_datetime(d[c], format="%d/%m/%Y %H:%M", errors="coerce")
    for c in ("reassignment_count", "reopen_count", "sys_mod_count"):
        d[c] = d[c].astype(int)
    d["row"] = range(len(d))
    return d.sort_values(["number", "sys_mod_count", "sys_updated_at", "row"])


def incidents(d):
    last = d.groupby("number").tail(1).set_index("number")
    waited = d["incident_state"].eq("Awaiting User Info").groupby(d["number"]).any()
    hours = (last["resolved_at"] - last["opened_at"]).dt.total_seconds() / 3600
    transfers = last["reassignment_count"]
    out = pd.DataFrame({
        "opened_at": last["opened_at"],
        "opened_month": last["opened_at"].dt.strftime("%Y-%m"),
        "priority": last["priority"].str[4:],
        "team": last["assignment_group"].replace("?", "Not recorded"),
        "category": last["category"].replace("?", "Not recorded"),
        "transfers": transfers,
        "transfer_band": transfers.map(lambda n: str(n) if n < 3 else "3 or more"),
        "waited_for_user": waited.map({True: "Yes", False: "No"}),
        "reopened": (last["reopen_count"] > 0).map({True: "Yes", False: "No"}),
        "hours_to_resolve": hours.round(2),
        "open_after_72h": (hours > 72).astype("Int64").where(hours.notna()),
        "missed_deadline": last["made_sla"].eq("false").astype(int),
        "mass_closure": last["closed_at"].between(*MASS_CLOSURE, inclusive="left").astype(int),
    })
    return out.rename_axis("incident_id").reset_index()


if __name__ == "__main__":
    table = incidents(events())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(OUT, index=False)
    print(len(table), "incidents")
