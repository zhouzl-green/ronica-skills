# Architecture inputs: Ferrywise

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** every request from outside is checked the same way, and the product teams stop building that check themselves [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| Fewer faults in the check | incidents a year caused by a service checking callers wrongly | 2 | 0 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Travellers | 400,000 accounts | no | web and phone apps, through one public API | [said 2026-04-06] |
| Our own staff | 60 | no | internal pages | [said 2026-04-06] |

1. **Book a crossing**: search, book, pay, change a booking, board. Each step is served by a different service. Unhappy paths: the booking service accepted a request that the timetable service would have refused, because each checks the caller in its own way. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** one check of the caller for the nine services behind the public API [said 2026-04-06]
- **Not doing:** deciding what a signed-in traveller may do with a single booking; the booking service keeps that [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Bookings, payments, timetables, tickets | one owning service each | 3 million bookings a year | 7 years | the traveller and our staff | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **A request from outside is checked once, in one place, in the same way for all nine services** [said 2026-04-06]
2. **The three product teams neither build nor maintain the check; the platform team, which has the security skill, owns it** [said 2026-04-06]
3. **No more than one extra part to run** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** outsiders on the internet: unknown callers, stolen sign-ins, floods of requests [said 2026-04-06]
- **Does not defend against:** an attacker who is already inside our private network; our own staff with production access [said 2026-04-06]
- **Exposed:** the public API, on the internet; the nine services are on a private network that nothing outside can reach [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** the payment provider [said 2026-04-06]
- **Runs on, operated by:** the company's cloud account; a platform team of four runs the shared parts [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** three product teams of five developers, and the platform team [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| More services behind the API | likely | two a year | [said 2026-04-06] |
| A second public API for partner companies | possible | next year | [said 2026-04-06] |
| A rule that calls inside the private network must be checked too | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| platform team | the team that runs the parts all services share | docs/owner-notes.md |
