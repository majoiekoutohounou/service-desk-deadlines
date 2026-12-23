# Dataset instructions

Paste into the custom instructions of the dataset `incidents`.

---

**Grain.** One row is one incident. Key: incident_id. Period: opened from February 2016 to February 2017, mostly March to May 2016.

**Main measure: missed rate** = SUM(missed_deadline) / COUNT(incident_id), with mass_closure = 0. Percentage with 1 decimal.
- mass_closure = 1 marks 3,112 incidents closed in bulk on 24 March 2016. Exclude them unless the user asks for them, and say so.
- Never count rows of the original event log.

**Durations.** Use MEDIAN(hours_to_resolve), not the average. Empty means the resolution time is unknown.

**Always** give the number of incidents behind a rate. Under 50 incidents, give no rate.
**Never** say that transfers or waiting cause a missed deadline. Say "is associated with".
**Always** warn that critical and high priorities are flagged late almost every time, whatever the resolution time.
