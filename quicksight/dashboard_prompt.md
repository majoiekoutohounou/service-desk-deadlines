# Prompt to generate the dashboard

Ask for the preview of the plan first. Correct it, then generate.

---

Create an analysis from the dataset incidents for the head of an IT service desk. It must help decide which incidents need attention before their deadline.

Filter everything on mass_closure = 0, except the note described below.
Measure: missed rate = sum(missed_deadline) / count(incident_id), percentage with 1 decimal. Compute the sums before dividing.

Sheet 1, "Are we on time?":
- three KPIs: number of incidents, missed rate, median of hours_to_resolve;
- a horizontal bar chart of missed rate by transfer_band;
- a horizontal bar chart of missed rate by priority, titled "Critical and high: check the target, not the team";
- a text note: "3,112 incidents closed in bulk on 24 March 2016 are excluded. With them the rate is 36.6%."

Sheet 2, "Where to act":
- a table by team: incidents, missed rate, missed incidents, sorted by missed incidents, at least 50 incidents.

Filters: opened_month, priority, team. One accent color. No pie chart.

---

**Check before publishing:** 21,806 incidents, 30.2%, median 18.6 hours.
