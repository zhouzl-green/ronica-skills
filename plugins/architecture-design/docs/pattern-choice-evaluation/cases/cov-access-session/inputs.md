# Architecture inputs: Rotaleaf

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** shift managers plan the rota in one place, and a person who leaves the company is out of it at once [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| No access after leaving | leavers still able to open the rota a day later | about 3 a month | 0 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Shift managers and staff of our care homes | 600 | no | a web page, in a browser | [said 2026-04-06] |

1. **Plan and swap shifts**: a manager publishes the rota; staff sign in, see their shifts and ask for swaps. Unhappy paths: a staff member is dismissed while signed in on a phone; a shared computer in the staff room is left signed in. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** sign-in, the rota and swaps, in one application [said 2026-04-06]
- **Not doing:** payroll; any second application [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Rotas and swap requests | this system | 40,000 shifts a year | 3 years | the staff of the same care home | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **A manager ends a person's access and it stops within a minute, on every device where that person is signed in** [said 2026-04-06]
2. **One application and nothing else to run or buy** [said 2026-04-06]
3. **Staff stay signed in for a working day without typing the password again** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** a former employee who is still signed in; a signed-in browser left open on a shared computer [said 2026-04-06]
- **Does not defend against:** staff forging records; outsiders [said 2026-04-06]
- **Exposed:** the web page, on the internet [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** none [said 2026-04-06]
- **Runs on, operated by:** one server at a hosting company; one developer looks after it [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** one team of two developers [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| A second application that should share the sign-in | unlikely | none | [said 2026-04-06] |
| Programs of other companies calling it | unlikely | none | [said 2026-04-06] |
| Sign-in through the company directory | possible | in two years | [said 2026-04-06] |
| More care homes | likely | two a year | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| leaver | a person whose work at the company has ended | docs/owner-notes.md |
