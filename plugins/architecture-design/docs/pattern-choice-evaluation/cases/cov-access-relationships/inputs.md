# Architecture inputs: Sketchbay

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** people share a drawing or a folder with exactly the people and teams they choose, and every part of the product agrees on who may see it [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| No wrong answers | support cases a month where search or export showed a drawing its owner had not shared | about 15 | 0 | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Designers and their colleagues at customer companies | 200,000 | no | a web application | [said 2026-04-06] |

1. **Share**: a designer shares one drawing with a colleague, or a folder with a team; everything inside the folder follows. Unhappy paths: a person is removed from a team and must lose the team's folders at once; search shows a drawing that the editor refuses to open. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** who may view or edit each drawing and folder, for the editor, search and export services [said 2026-04-06]
- **Not doing:** sign-in, which exists [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Drawings and folders | the editor service | 80 million drawings | while the account exists | whoever the owner shared them with | [said 2026-04-06] |
| Who shared what with whom, and who is in which team | this system | 500 million facts | while the account exists | the services | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **Access to a single drawing follows what its owner shared, with a person or with a team** [said 2026-04-06]
2. **Access passes down: from a company to its teams, from a folder to what is in it** [said 2026-04-06]
3. **The editor, search and export give the same answer for the same person and drawing** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** a signed-in user opening a drawing that nobody shared with them [said 2026-04-06]
- **Does not defend against:** staff forging records; outsiders [said 2026-04-06]
- **Exposed:** the web application, on the internet [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** none [said 2026-04-06]
- **Runs on, operated by:** the company's cloud account; an operations team of six [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** four teams of six developers [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| More kinds of thing to share, such as comments and libraries | likely | this year | [said 2026-04-06] |
| Deeper nesting of folders and teams | likely | this year | [said 2026-04-06] |
| Rules that depend on the time of day or the device | unlikely | none | [said 2026-04-06] |
| A fixed set of three job titles replaces sharing | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| share | to give a chosen person or team the right to view or edit one drawing or folder | docs/owner-notes.md |
