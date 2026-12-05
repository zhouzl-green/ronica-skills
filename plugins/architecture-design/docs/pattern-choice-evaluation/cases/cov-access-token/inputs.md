# Architecture inputs: Quillmark

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** staff sign in once and reach all five of our applications, and no application of ours keeps a password [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| One sign-in | times a day a member of staff types a password | about 6 | 1 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Our own staff | 2,500 | no | five web applications and a phone app, each built by a different team | [said 2026-04-06] |
| Applications of two partner companies that act for a member of our staff | 2 | yes | our APIs | [said 2026-04-06] |

1. **Work across applications**: a member of staff signs in in the morning and moves between ordering, stock, invoices, reports and the help desk. Unhappy paths: a person leaves the company; a partner's application must read that person's orders without ever seeing the password. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** sign-in for the five applications, the phone app and the two partner applications [said 2026-04-06]
- **Not doing:** what each person may do inside an application; each application decides that itself [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Accounts and sign-in records | the company directory, which already offers sign-in for other software | 2,500 accounts | 2 years | the security team | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **One sign-in covers all five applications and the phone app** [said 2026-04-06]
2. **No application of ours stores or sees a password, and a partner's application acts for a person without getting it** [said 2026-04-06]
3. **A sixth application joins without a change to the other five** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** a stolen password being tried against each application; a partner's application doing more than the person allowed [said 2026-04-06]
- **Does not defend against:** staff forging records; outsiders [said 2026-04-06]
- **Exposed:** the applications and the APIs, on the internet [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** the company directory, run by the IT department; the two partners' applications [said 2026-04-06]
- **Runs on, operated by:** the company's cloud account; the IT department runs the directory [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** five teams of four to six developers, one for each application [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| More applications | likely | one or two a year | [said 2026-04-06] |
| More partner applications | likely | this year | [said 2026-04-06] |
| Automated jobs that call the APIs without a person | possible | next year | [said 2026-04-06] |
| The directory is replaced | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| directory | the company's list of staff accounts | docs/owner-notes.md |
