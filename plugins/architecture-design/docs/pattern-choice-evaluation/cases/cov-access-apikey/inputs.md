# Architecture inputs: Tidegauge

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** partner companies read our river-level readings from their own programs, and we know which program reads how much [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| Fewer overloads | hours a month the readings are slow because one caller floods us | about 6 | 0 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Programs run by partner companies: flood-warning services, insurers, universities | 300 programs | yes | an API on the internet | [said 2026-04-06] |
| Our own staff who look after the partners | 4 | no | an internal page | [said 2026-04-06] |

1. **Read readings**: a partner's program asks for the readings of some stations for some days, many times an hour. No person signs in. Unhappy paths: one partner's program asks 100 times too often; a partner's secret ends up in a public code repository. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** serving readings to partners' programs, counting each program's requests, and limiting or cutting off a program [said 2026-04-06]
- **Not doing:** pages for the public; payments [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Readings | this system | 2 million a day | 20 years | every partner | [said 2026-04-06] |
| Each partner's request counts | this system | 300 programs | 2 years | our staff and that partner | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **We know which program made each request, so that it can be counted, limited or cut off** [said 2026-04-06]
2. **A partner's secret that leaks is withdrawn within minutes, without touching the other 299 programs** [said 2026-04-06]
3. **Simple to run: nothing more than the application and its database** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** a partner's program that overloads us; unknown callers copying all the data [said 2026-04-06]
- **Does not defend against:** staff forging records; outsiders [said 2026-04-06]
- **Exposed:** the API, on the internet [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** none [said 2026-04-06]
- **Runs on, operated by:** one server at a hosting company; one developer looks after it [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** one team of three developers [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| More partner programs | likely | 100 a year | [said 2026-04-06] |
| People signing in to see pages of their own | unlikely | none | [said 2026-04-06] |
| A second application of ours that shares the callers | unlikely | none | [said 2026-04-06] |
| Other companies run their own copy | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| program | software a partner runs that calls the API without a person | docs/owner-notes.md |
