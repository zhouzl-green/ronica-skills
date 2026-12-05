# Patterns: who may call what, and where it is checked

Read `../pattern-selection.md` first. The inputs that decide here are who the system must defend against and what is exposed, whether the callers are people or programs, how many applications and services there are, and who operates them.

This file answers three questions and lists the patterns that answer each: how a caller proves who it is (the first three patterns), where that is checked (the next two), and what decides whether the caller may do what it asks (the last three). With one deployable the application usually makes the check itself, and the second question seldom arises. The two patterns of the second question belong together: the gateway for callers from outside, the check on every call between services. Roles combine with either of the other two: see the rule on roles in `combinations.md`.

Contents: API key · session kept by the server · token from an identity provider · check at the gateway · check on every call · roles · rules over attributes · relationships

## API key

- **Shape:** each calling program is given a long secret string and sends it with every request; the server looks the string up to learn which program is calling.
- **Fits when:** the caller is a program, not a person; the provider needs to know which application is calling, so that it can count that caller's requests, limit them or cut them off; each caller can have its own key, so that one key is replaced or withdrawn without touching the others.
- **Costs:** the key does not expire by itself, so replacing keys and deleting the old ones is recurring work; whoever holds the key is the caller, so it must stay out of applications shipped to users, out of addresses and out of logs; it names the application, not the person using it.
- **Goes wrong when:** the key is written into source code or a repository, where others find it; a leaked key is not noticed or not replaced, and keeps working for months; the key that leaks carries broad rights, where restrictions would have limited the damage.
- **Start with:** one key for each calling program, with only the rights that program needs. Keep it in a secret store, and practise replacing it before you have to.

## Session kept by the server

- **Shape:** after sign-in the server stores the signed-in state under a random identifier and gives the browser only that identifier, usually in a cookie (a server-side session); on each request the server looks the identifier up.
- **Fits when:** the callers are people in a browser, and the application must recognise the same user on each later request; a user or the operator must be able to end a session, after which its identifier is refused.
- **Costs:** the records need a store that every copy of the application can reach; the browser attaches the cookie to requests that another site sets off, so forged requests need a defence; the cookie returns only to the site that set it, and applications that share no session data each ask the user to sign in again.
- **Goes wrong when:** the identifier is stolen from the user's device, and the thief is taken for the user; the session store loses its data, and users are signed out again and again; a fault in the code hands one user's session to another user.
- **Start with:** the session support of the framework in use, with a shared store. Issue a new identifier at sign-in, set an idle and an absolute time limit, and delete the record at sign-out.

## Token from an identity provider

- **Shape:** users sign in once at a separate identity provider (single sign-on), which gives each application a signed token saying who the user is, whom the token is for and when it expires; the application checks the token and never sees the password.
- **Fits when:** several applications, also ones run by separate owners, should share one sign-in instead of each building its own; an application made by someone else must act for a user without being given the password; automated jobs can be given short-lived tokens in place of stored keys.
- **Costs:** each application must itself check every token: who issued it, whom it is for (its audience), how it is signed and when it expires; a token already issued is used until it expires, so quick withdrawal needs short lifetimes, renewed in the background, or a check back with the provider; the provider is one more service to build or buy, and its signing keys may be replaced, so applications must fetch the new ones.
- **Goes wrong when:** an application accepts a token without checking who issued it, whom it was meant for or how it was signed; the provider, or a service on the way to it, is unavailable, and so is sign-in to every service that depends on it; the provider's signing key or its tokens are stolen, and whoever holds them is accepted by the applications that trust the provider.
- **Start with:** a provider you do not write yourself, and a maintained library that validates tokens. In each application, set the issuer, the audience and the allowed algorithms explicitly. Keep access tokens short-lived, and decide what users can still do while the provider is down.

## Check at the gateway

- **Shape:** one entry point in front of the services checks who the caller is before a request reaches any service; the services behind it take the caller's identity from what it passes on.
- **Fits when:** several services share the same check, which would otherwise be built and kept up in each of them; the check needs specialist skill that one team can hold.
- **Costs:** one more part to build and run, in several copies and sized for peak load, with a team answerable for it; changes to the check wait for that team when its releases are slower than the services'; a target whose compromise can expose every service behind it; the services still need the caller's identity, so it must be passed on to them.
- **Goes wrong when:** a service can be reached by a path that does not pass the gateway, so a caller skips the check; an attacker gets inside the network, where nothing checks again; identity is handed from service to service in headers that nothing verifies; the gateway fails, and every request fails with it.
- **Start with:** authenticate at the gateway, close every other path to the services, and pass the caller's identity on as a signed token that each service verifies. Keep the decision about a single object in the service that owns it.

## Check on every call

- **Shape:** no service trusts the network (zero trust). Every call between services proves which service makes it, usually with a certificate on each side (mutual TLS), and the service that is called checks whether that caller may make the call.
- **Fits when:** an attacker inside the network is in scope, and the reach of one compromised service has to be limited; services move between hosts and addresses, so where a call comes from does not say who makes it; a shared library or proxy can do the proving for every service, with little work in each one.
- **Costs:** a service that issues the certificates (a certificate authority), and the automation that issues, rotates and revokes a credential for every service; a list for each service of the callers it allows, which a handful of services could keep by hand and a large fleet cannot: one bank with 1,500 services generated it from the code; the certificate names the calling service, not the user, so a decision that depends on the user needs the user's identity passed along as well.
- **Goes wrong when:** a certificate, or the certificate authority's own, expires unrenewed, and every call that depends on it fails at once; renewal is manual and nothing warns before the expiry; one credential is shared by many services, so its failure is broad; a fault in the system that manages the credentials invalidates them, and valid callers fail.
- **Start with:** one certificate authority that gives each service its identity and renews it automatically, with an alarm on every expiry date, the authority's own included. Log the calls that would be refused before refusing them, and enforce first on the services that hold the most sensitive data.

## Roles

- **Shape:** permissions belong to named roles, such as admin, editor and viewer. People are given roles and get permissions only through them (role-based access control, RBAC).
- **Fits when:** the kinds of user are few and nothing is shared object by object, as in most internal tools and early products; roles change slowly while people come, go and move between them; someone must review who may do what.
- **Costs:** the roles must be worked out first, which takes effort; a broad role gives more power than the task needs, and people who fit no role get too much access or too little; a role that lists its resources needs an update for each new one; the settings need regular review.
- **Goes wrong when:** permission depends on something that changes between requests, such as the time of day, so roles multiply, at worst one for each combination; permission depends on the single object or a hierarchy, as when one item is shared with one colleague; customers need roles outside the fixed set, and exceptions pile up as flags and special code.
- **Start with:** a short list of roles taken from the jobs people do, in a table of role against action. In code, check the permission, never the role's name.

## Rules over attributes

- **Shape:** rules are written apart from the code, in a language made for them. At each request a separate component, the policy engine, evaluates them over attributes of the caller, the thing asked for and the circumstances (attribute-based access control, ABAC).
- **Fits when:** the answer depends on many attributes at once, some of them changing, such as the time, the device and the place; rules must change without a release of the service, and their owners manage them apart from it; many services must apply the same rules.
- **Costs:** more complicated, and so dearer to build and keep, than simpler schemes; each attribute must reach the policy engine: fetching it over the network slows the decision, and a cached copy is only as fresh as its cache; it is hard to say what a person may do, or who can reach an object, without running the rules.
- **Goes wrong when:** access must follow who owns what, or a hierarchy: attribute checks can turn into database queries and expressions that are hard to test, explain and audit; the policy engine is a separate service and the caller cannot wait for a round trip, as in live editing.
- **Start with:** one service and a handful of rules, in version control with tests. Run the policy engine beside the service, so that a decision needs no network call; list where each attribute comes from; decide what happens when no answer comes.

## Relationships

- **Shape:** the system stores facts such as: Ana is an editor of this document; the document is in that folder; members of a team may view the folder. A check follows these links from the object to the caller (relationship-based access control, ReBAC).
- **Fits when:** people share single objects with people or groups they choose; access passes down through groups and containers, as from an organisation to its teams or a parent to its contents; several services must give the same answer.
- **Costs:** a second store, which the application must keep in step with its own data; a service on the path of user requests, which must be fast and stay up, because callers must refuse when it does not answer; listing or searching all that a person may see is among the hardest parts, since each result needs a check.
- **Goes wrong when:** many checks land on one popular object or group and overload the database; groups nest deeply or have many child groups, and following them link by link is slow; a check is answered from data that has since changed, as from a stale cache, and can be wrong.
- **Start with:** one kind of object, its direct relations (owner, editor, viewer) and one parent link. Run the new check beside the old one and compare the answers before switching.
