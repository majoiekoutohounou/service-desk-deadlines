# Why do we miss our deadlines?

**A case study in AI business analysis.** Real, anonymised ServiceNow data: 24,918 incidents handled by an IT company in 2016. The client conversation is fictional.

## The question

The head of a service desk says: *"Our report shows 6.5% of deadlines missed. Our users say it is much worse. Who is right?"*

## The answer: the users

| How it is counted | Deadlines missed |
|---|---|
| By row in the export, as in the report | **6.5%** |
| By incident | 36.6% |
| By incident, without the mass closure of 24 March | **30.2%** |

One incident has several rows, one per update, and the "missed" flag is almost always set on the last one only. Counting rows hides the problem.

The opposite trap exists too. On 24 March 2016, between 6 and 8 p.m., 3,112 incidents were closed at once and 80.9% were flagged late. Among moderate incidents solved within a day, 70.7% were flagged late in that batch, against 0.8% normally. That is record keeping, not poor service.

## Three findings

1. **The alarm rings after the fire.** 99.3% of "missed" flags appear when the incident is already closed.
2. **Critical and high priorities miss 98-99% of the time**, even when solved within 4 hours (95.6%). Either the target cannot be met or the setting is wrong. Ask before blaming a team.
3. **Incidents that travel are late.** 15.7% missed with no transfer, 71.8% with three or more. This is a link, not proof of a cause: hard incidents travel more.

## The recommendation

**Warn at 72 hours.** Any moderate or low incident still open after three days goes to a named person. Chosen on February to April, tested on May: it catches **99.7%** of future misses, and 82.6% of alerts are justified.

No AI is needed for that alert. The agent is useful elsewhere: answering the manager's questions with the right counting rule.

## Read the case

1. [Questions to the client](docs/01_questions_to_the_client.md)
2. [Counting rules and traps](docs/02_counting_rules.md)
3. [Recommendation and pilot](docs/03_recommendation.md)
4. [Amazon Quick Sight kit: dashboard, agent, 20 test questions](quicksight/)

## Run it

Download the [incident event log](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log) (CC BY 4.0), put `incident_event_log.csv` in `data/`, then:

```bash
pip install -r requirements.txt
python src/build_incidents.py
python src/analyse.py
python src/expected_answers.py
pytest
```

## Limits

- One company, mostly March to May 2016. The method transfers, the figures do not.
- The meaning of the deadline flag is not documented precisely. I read `made_sla = false` as "deadline missed"; the client must confirm.
- 1,339 of the 21,806 normal incidents have no resolution time. They are left out of the alert test.
- The dashboard and the agent are specified and ready to load, not deployed yet.

Data: Amaral, C., Fantinato, M., & Peres, S. (2018). *Incident management process enriched event log*. UCI Machine Learning Repository. https://doi.org/10.24432/C57S4H

*Majoie Koutohounou, AI Business Analyst*
