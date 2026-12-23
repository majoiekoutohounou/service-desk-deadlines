"""Every figure quoted in the documents comes from here."""
import csv
import json

import pandas as pd

from build_incidents import OUT, ROOT, events


def pct(s):
    return round(100 * float(s.mean()), 1)


def alert(t, hours):
    """Warn when an incident is still open after this many hours."""
    late = t["hours_to_resolve"] > hours
    missed = t["missed_deadline"].eq(1)
    return {"alerts": int(late.sum()), "share_of_incidents": pct(late),
            "alerts_that_end_missed": pct(missed[late]), "missed_that_were_alerted": pct(late[missed])}


def run():
    d, t = events(), pd.read_csv(OUT, dtype={"incident_id": str})
    normal = t[t["mass_closure"] == 0]
    mass = t[t["mass_closure"] == 1]
    flagged = d[d["made_sla"].eq("false")]
    fast = lambda x: x[(x["hours_to_resolve"] <= 24) & (x["priority"] == "Moderate")]
    usual = normal[normal["priority"].isin(["Moderate", "Low"]) & normal["hours_to_resolve"].notna()]
    train, test = usual[usual["opened_month"] < "2016-05"], usual[usual["opened_month"] == "2016-05"]
    by = lambda c: {str(k): {"incidents": int(len(g)), "missed_pct": pct(g["missed_deadline"])} for k, g in normal.groupby(c)}
    return {
        "events": len(d), "incidents": len(t),
        "missed_pct": {"counting_rows": pct(d["made_sla"].eq("false")), "counting_incidents": pct(t["missed_deadline"]),
                       "without_mass_closure": pct(normal["missed_deadline"])},
        "mass_closure": {"incidents": len(mass), "missed_pct": pct(mass["missed_deadline"]),
                         "resolved_in_24h_missed_pct": pct(fast(mass)["missed_deadline"]),
                         "same_group_normal_days_missed_pct": pct(fast(normal)["missed_deadline"])},
        "flag_set_at_closing_pct": pct(flagged["incident_state"].eq("Closed")),
        "normal_incidents": len(normal), "missing_resolution_time": int(normal["hours_to_resolve"].isna().sum()),
        "by_priority": by("priority"), "by_transfers": by("transfer_band"), "by_waiting": by("waited_for_user"),
        "urgent_resolved_in_4h": (lambda u: {"incidents": len(u), "missed_pct": pct(u["missed_deadline"])})(
            normal[normal["priority"].isin(["Critical", "High"]) & (normal["hours_to_resolve"] <= 4)]),
        "alert_choice_before_may": {h: alert(train, h) for h in (24, 48, 72, 96)},
        "alert_test_in_may": {h: alert(test, h) for h in (24, 48, 72, 96)},
        "median_hours": round(float(normal["hours_to_resolve"].median()), 1),
    }


if __name__ == "__main__":
    r = run()
    (ROOT / "results" / "results.json").write_text(json.dumps(r, indent=2) + "\n")
    print(json.dumps(r, indent=1))
