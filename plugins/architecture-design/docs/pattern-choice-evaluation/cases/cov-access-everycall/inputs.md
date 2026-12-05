# Architecture inputs: Vaultmere

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** if one service is taken over, the attacker reaches only what that service is allowed to call [said 2026-04-06]
- **Judged by:** the owner [said 2026-04-06]

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| Smaller reach | services an attacker could call from one taken-over service | all 40 | the 2 or 3 that service needs | [said 2026-04-06] |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
| Shops that take card payments | 9,000 | yes | a public API | [said 2026-04-06] |
| Our own staff | 120 | some | internal pages | [said 2026-04-06] |

1. **Take a payment**: a shop's request passes through fraud checks, the card networks, the ledger and notifications, about 12 calls between services. Unhappy paths: a service with a known fault is taken over from outside; a service is restarted on another machine with another address. [said 2026-04-06]

## 3 Scope and design freedom

- **First version does:** the calls between the 40 services [said 2026-04-06]
- **Not doing:** the check of shops at the public API, which exists and stays [said 2026-04-06]
- **Design freedom:** nothing exists yet; the system is built new [said 2026-04-06]

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
| Card payments and ledger lines | the ledger service | 60 million payments a year | 10 years | the shop and our finance staff | [said 2026-04-06] |

## 5 Quality goals, ranked

1. **A service accepts a call only from the services that are allowed to call it, and can tell which service is calling** [said 2026-04-06]
2. **A taken-over service or a machine inside the network gains nothing from being inside** [said 2026-04-06]
3. **The product teams add little code for it: the platform team's shared proxy does the proving** [said 2026-04-06]

- **When they conflict:** a higher goal wins over a lower one [said 2026-04-06]
- **Defends against:** an attacker who has taken over one service or one machine inside the network; an outsider at the public API [said 2026-04-06]
- **Does not defend against:** our own staff with production access acting in bad faith [said 2026-04-06]
- **Exposed:** the public API, on the internet; the calls between services, to anything that gets inside the network [said 2026-04-06]

## 6 Constraints and stage

- **Stage:** nothing is live; there is no data and no interface to keep [said 2026-04-06]
- **Must be kept:** nothing [said 2026-04-06]
- **External systems and their limits:** the card networks; the payment-card security standard, whose auditor asks for this [said 2026-04-06]
- **Runs on, operated by:** the company's cloud account, where services move between machines and addresses many times a day; a platform team of eight runs deployment, monitoring and a proxy beside every service [said 2026-04-06]
- **Acceptable downtime:** half a day [said 2026-04-06]
- **Team, time, money:** ten product teams and the platform team [said 2026-04-06]

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
| More services | likely | ten a year | [said 2026-04-06] |
| A second cloud region | possible | in two years | [said 2026-04-06] |
| Fewer services | unlikely | none | [said 2026-04-06] |

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| taken over | controlled by an attacker through a fault in its code | docs/owner-notes.md |
