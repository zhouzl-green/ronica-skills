# Patterns: which choices combine

Read `../pattern-selection.md` first. Patterns compose, one per structural question. These rules say which choices force or exclude another; a rule may require a second pattern from the same catalogue file. Check the set you are about to recommend against them (step 5). The source of each rule is in `provenance/combinations.md`.

| # | If you choose | Then |
| --- | --- | --- |
| 1 | One deployable (modular monolith) | The modules run in one process and share one database. Each module keeps its data in its own schema, and no module reads another's tables. A database server for each module is not needed: a schema for each is the light form of database per service |
| 2 | Microservices | Each service keeps its data private, reachable only through its API. A database shared between services couples them twice: when they are developed (schema changes must be coordinated) and when they run (one service's transactions can block another's) |
| 3 | Database per service | No transaction spans two services. A business action that spans two runs as a saga: a sequence of local transactions, with compensating transactions that undo the completed steps |
| 4 | Separately deployed services that share one database, as Service-based may | No table is written by more than one service. Every schema change stays backward-compatible with the current and the previous version of all services, and schema changes still need coordinating |
| 5 | Event sourcing | Queries need a read model (CQRS) built from the events |
| 6 | Publish and subscribe from a part that also writes a database | A transactional outbox, or event sourcing. Without one, an event can be lost, or sent for a change that was rolled back |
| 7 | Webhook | The consumer has an address the provider can reach. Where nothing may be exposed, the consumer polls, or holds a connection it opened |
| 8 | Do the work in the request | The slowest step fits inside the caller's deadline. Otherwise accept the request, return where its status can be read, and run it as a job with a status |
| 9 | Work queue, or a job that is retried | The work is safe to run twice, because a message may be delivered more than once |
| 10 | Several stateless copies | No state in the process: sessions, jobs and files live in a shared store |
| 11 | Shared copy, tenant column | Every request, background job and message carries the organisation, and every access to a shared table, cache or queue is checked against it. Otherwise data crosses organisations |
| 12 | Choreography | Only for simple flows with few participants. Once a flow is complex, needs its state tracked in one place, or needs compensation, it needs orchestration |
| 13 | CQRS | Readers may see stale data. A decision taken on data from the read model must detect and handle that |
| 14 | Strangler fig | One place in front, a proxy or an interface that all callers use, routes each request to the old or the new system |
| 15 | Serverless functions | No state in the process between calls, as in rule 10, and no step that runs longer than the provider's time limit. Longer work is split into steps that keep their state in a store, or it runs on a long-running copy |
| 16 | Check at the gateway | Every other path to a service is closed, and the gateway proves itself to each service. The caller's identity is passed on in a form the service can verify, not in a header taken on trust. Each service still decides whether this caller may do this action on this object |
| 17 | A token that names the caller (from the gateway, an identity provider or another service) | Every service that receives it validates it before use: the signature against the issuer's keys, the issuer, the audience, and the expiry. A token meant for another service is rejected. A valid signature proves who issued the token; it does not permit the request |
| 18 | Check on every call, with certificates | The certificates are short-lived and are rotated automatically. The expiry of every certificate, that of the service which issues them included, is watched: one that lapses can stop every call that depends on it |
| 19 | Check on every call | Proving which service calls is not permission. Each service also needs a rule that says which callers may do what, and where a decision depends on the user, the user's identity travels in its own token, separate from the service's identity |
| 20 | Sessions kept by the server, with several stateless copies or serverless functions | The sessions live in a shared store outside the copies, with an expiry, never in a copy's memory, and requests are not pinned to a copy. Every request then depends on that store |
| 21 | Shared copy, tenant column, or shared application, separate data | The organisation is taken from the verified identity, and a request without it is rejected. An organisation named by the client only says which of the caller's organisations is meant: it is still checked against the verified identity. Rule 11 says where the organisation must travel |
| 22 | Roles | When permission also depends on a condition or on the single object, keep the roles and add a rule on an attribute for the condition, or a relationship for the object. A new role for each combination multiplies the roles |
