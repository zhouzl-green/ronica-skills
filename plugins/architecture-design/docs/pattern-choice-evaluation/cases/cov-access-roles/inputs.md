# Architecture inputs: Clinicdesk

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** each member of the clinic's staff sees and does what the job needs, and the yearly audit can read who may do what [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| A readable audit | days the yearly review of access takes | 10 | 1 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Receptionists, nurses, doctors and one administrator of our own clinic | 45 | no | a web page on the clinic's network | [said 2026-04-06] |

1. **See a patient**: reception books the visit; a nurse records measurements; a doctor writes the notes and the prescription; the administrator corrects bookings. Unhappy paths: a receptionist opens clinical notes; a nurse who becomes a doctor keeps the old rights. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** what each kind of staff may see and do [said 2026-04-06]
- **Not doing:** patients signing in; any sharing of a single record with a chosen person [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Bookings | this system | 30,000 a year | 10 years | all staff | [said 2026-04-06] |
| Clinical notes and prescriptions | this system | 30,000 a year | 10 years | nurses and doctors only | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **What a person may do follows from the job: receptionist, nurse, doctor or administrator** [said 2026-04-06]
2. **The auditor reads on one page who may do what** [said 2026-04-06]
3. **When a person changes job, one change moves all their rights** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** staff seeing or changing what their job does not need [said 2026-04-06]
- **Does not defend against:** staff forging records; outsiders [said 2026-04-06]
- **Exposed:** the web page, on the clinic's network only [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** none [said 2026-04-06]
- **Runs on, operated by:** one server in the clinic; an outside technician looks after it [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** one team of three developers [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| Staff join, leave or change job | likely | every month | [said 2026-04-06] |
| A fifth kind of staff | possible | in two years | [said 2026-04-06] |
| Rights that depend on the time of day, the place or the single patient | unlikely | none | [said 2026-04-06] |
| A second clinic that must not see this clinic's patients | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| kind of staff | receptionist, nurse, doctor or administrator | docs/owner-notes.md |
