# Architecture inputs: Tradegate

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** who may open a trading document is decided by one set of rules that the compliance team owns and changes without waiting for a release [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| Faster rule changes | days from a new compliance rule to its use in every service | about 30 | 1 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Traders, analysts and compliance staff of our own bank | 3,000 | no | internal web applications | [said 2026-04-06] |
| The compliance team that writes the rules | 6 | no | their own editor for rules | [said 2026-04-06] |

1. **Open a document**: a person asks for a research note or an order record; the answer depends on the person's desk and country, the document's classification and client, whether the market is open, and whether the device belongs to the bank. Unhappy paths: a new rule forbids one desk a class of documents from tomorrow; two services answer the same request differently. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** the decision whether a person may open or change a document, for twelve services [said 2026-04-06]
- **Not doing:** sign-in, which exists; sharing a document with a chosen person [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Research notes and order records | the service that produces each | 5 million documents | 10 years | decided by the rules | [said 2026-04-06] |
| The rules | the compliance team | about 200 rules | 10 years | compliance and audit | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **A decision can use many facts at once: the person's desk and country, the document's classification, the time and the device** [said 2026-04-06]
2. **The compliance team changes a rule without a release of any service, and the change is in force everywhere the same day** [said 2026-04-06]
3. **All twelve services give the same answer to the same request** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** staff opening documents their desk, country or the hour forbids [said 2026-04-06]
- **Does not defend against:** staff forging records; outsiders [said 2026-04-06]
- **Exposed:** the internal applications, on the bank's network [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** the staff directory; the market calendar [said 2026-04-06]
- **Runs on, operated by:** the bank's own data centre; an operations team of ten [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** six teams of seven developers [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| New rules and changed rules | likely | every month | [said 2026-04-06] |
| New facts a rule may use, such as the client's country | likely | twice a year | [said 2026-04-06] |
| People sharing a single document with a colleague of their choice | unlikely | none | [said 2026-04-06] |
| Fewer than three kinds of user | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| classification | the label that says how restricted a document is | docs/owner-notes.md |
