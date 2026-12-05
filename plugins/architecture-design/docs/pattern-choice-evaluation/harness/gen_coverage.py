"""Write one case per structure pattern of the catalogue, one for serverless functions and one per access pattern: inputs that match that pattern's sourced 'Fits when' line."""
import json
import pathlib
import sys

S = "[said 2026-04-06]"
TPL = """# Architecture inputs: {name}

- **Status:** Ready for design (2026-04-06, confirmed by the owner)
- **Covers:** one system
- **Last updated:** 2026-04-06
- **Sources read:** docs/owner-notes.md (2026-04-06)

## 1 Goal and outcomes

- **Goal:** {goal} {S}
- **Judged by:** the owner {S}

| Outcome | Measure | Today | Target | Source |
| --- | --- | --- | --- | --- |
| {outcome} | {S} |

## 2 Users and key flows

| Role | About how many | Technical? | Reaches the system through | Source |
| --- | --- | --- | --- | --- |
{users}

{flows}

## 3 Scope and design freedom

- **First version does:** {does} {S}
- **Not doing:** {notdoing} {S}
- **Design freedom:** {freedom} {S}

## 4 Data and terms

| Data | The one owner | About how much | Kept for | Visible to | Source |
| --- | --- | --- | --- | --- | --- |
{data}

## 5 Quality goals, ranked

{goals}

- **When they conflict:** a higher goal wins over a lower one {S}
- **Defends against:** {defends} {S}
- **Does not defend against:** {notdefends} {S}
- **Exposed:** {exposed} {S}

## 6 Constraints and stage

- **Stage:** {stage} {S}
- **Must be kept:** {kept} {S}
- **External systems and their limits:** {external} {S}
- **Runs on, operated by:** {runs} {S}
- **Acceptable downtime:** {downtime} {S}
- **Team, time, money:** {team} {S}

## 7 Expected change

| Direction | Likely, possible or unlikely | Horizon | Source |
| --- | --- | --- | --- |
{changes}

## 8 Decided and open

**Decided:**

| Decision | By | When | Written in | For this design | Superseded by |
| --- | --- | --- | --- | --- | --- |
| No earlier technical decision exists | owner | 2026-04-06 | docs/owner-notes.md | - | - |

## Appendix A: Glossary

| Term | Meaning | Where it appears |
| --- | --- | --- |
| {term} | docs/owner-notes.md |
"""


def rows(*items: str) -> str:
    return "\n".join(f"| {i} | {S} |" for i in items)


def nums(*items: str) -> str:
    return "\n".join(f"{n}. **{i}** {S}" for n, i in enumerate(items, 1))


def flows(*items: str) -> str:
    return "\n".join(f"{n}. {i} {S}" for n, i in enumerate(items, 1))


COMMON = dict(S=S, notdefends="staff forging records; outsiders", kept="nothing", freedom="nothing exists yet; the system is built new",
              stage="nothing is live; there is no data and no interface to keep", downtime="half a day")
CASES = {
    "cov-layered": ("layered", dict(
        name="Deskpin", goal="staff find and book a free desk without asking around", outcome="Fewer double-booked desks | double bookings a week | about 10 | 0",
        users=rows("Our own office staff | 15 | no | a web page on the office network"),
        flows=flows("**Book a desk**: a person picks a day and a free desk; the booking is saved. Unhappy paths: the desk was taken a second earlier."),
        does="booking a desk for a day, and a list of who sits where", notdoing="meeting rooms, parking, visitors; anything for other companies",
        data=rows("Desks and bookings | this system | 15 bookings a day | 1 year | all staff"),
        goals=nums("The screens and rules can be reworked every week while we find out what staff want", "Low running cost: one small server", "No booking is lost"),
        defends="mistakes by our own staff, such as booking the wrong day", exposed="the web page, on the office network only",
        external="none", runs="one small server in the office; the developer looks after it", team="one developer, part time",
        changes=rows("What a booking needs (half days, favourites, reminders) keeps changing as staff try it | likely | every week this year",
                     "A second kind of thing to manage (rooms, parking) | unlikely | none", "Another way in beside the web page | unlikely | none", "Other companies use it | unlikely | none"),
        term="booking | one person, one desk, one day")),
    "cov-modular": ("modular monolith", dict(
        name="Fernhall", goal="one product runs the whole training business instead of four spreadsheets", outcome="Less re-keying | items typed twice a week | about 200 | under 20",
        users=rows("Our own staff: course planners, booking desk, finance, certificate office | 25 | no | a web page"),
        flows=flows("**Run a course**: planners publish a course; the booking desk takes bookings; finance invoices them; the certificate office issues certificates after attendance. Unhappy paths: a cancelled course with paid bookings; a certificate for a no-show."),
        does="four areas, each with its own rules and its own data: course catalogue, bookings, invoicing, certificates", notdoing="access for trainees or customers; anything sold to other companies",
        data=rows("Courses | course catalogue | 300 a year | 10 years | all staff", "Bookings | bookings | 6,000 a year | 10 years | all staff",
                  "Invoices and payments | invoicing | 6,000 a year | 10 years | finance only", "Certificates | certificates | 5,000 a year | 30 years | all staff"),
        goals=nums("A change in one area's rules does not break another area", "Simple to run: one thing to deploy and one deployment pipeline", "The split between the four areas can still be moved after the first year of use"),
        defends="mistakes by our own staff", exposed="the web page, on the office network only", external="none",
        runs="one server at a hosting company; one developer looks after it", team="one team of five developers who release together",
        changes=rows("Where a rule belongs moves between areas, for example who owns cancellations | likely | during the first year", "Other companies use it | unlikely | none",
                     "Another way in beside the web page | unlikely | none", "A second team with its own release days | unlikely | none"),
        term="booking | one trainee on one course date")),
    "cov-ports": ("ports and adapters", dict(
        name="Quillmark", goal="a quotation is priced the same way whoever asks for it and wherever the prices come from", outcome="Fewer wrong quotations | corrected quotations a month | about 40 | under 5",
        users=rows("Our own sales staff | 12 | no | a web form", "Partner companies' ordering systems | 3 systems | yes | an interface for programs, from next year"),
        flows=flows("**Quote**: a request comes in; current supplier prices are looked up; the pricing rules give the quotation; it is stored and sent back. Unhappy paths: the supplier price service does not answer; a price changed between request and acceptance."),
        does="pricing rules, quotations, and the web form for sales staff", notdoing="orders and invoicing",
        data=rows("Quotations and the pricing rules | this system | 20,000 quotations a year | 7 years | sales staff"),
        goals=nums("The pricing rules are tested on their own, without the web form, the supplier price service or the database", "A new way in, or a new price supplier, is added without touching the pricing rules", "The supplier's own terms and codes do not appear in our rules"),
        defends="mistakes by our own staff; a partner system sending a malformed request", exposed="the web form; from next year an interface for partner systems",
        external="a supplier price service, replaced by another supplier's service once already; it answers within 2 seconds or not at all",
        runs="one server at a hosting company; one developer looks after it", team="one team of four developers",
        changes=rows("Requests also arrive from partner ordering systems and from an email inbox | likely | within a year", "The supplier price service is replaced by another supplier's | likely | within two years",
                     "The database product is replaced | possible | none", "Other companies use it | unlikely | none"),
        term="quotation | a priced offer for one request, valid for 30 days")),
    "cov-pipeline": ("pipeline", dict(
        name="Grainline", goal="each night's field survey files become one checked report by morning", outcome="Report ready on time | mornings the report is late, a month | about 6 | 0",
        users=rows("Our own analysts | 6 | yes | they read the finished report; nobody works in the system while it runs"),
        flows=flows("**Nightly run**: the day's survey files are read; each record is cleaned; records are classified; statistics are computed; the report is written. Each step has one task, takes the previous step's output and hands on a defined result. Unhappy paths: a malformed file; a run that stops halfway."),
        does="the nightly run and the report", notdoing="screens for entering or editing data; anything interactive",
        data=rows("Survey files, the result of each step, and the report | this system | 2 GB a night | 5 years | analysts"),
        goals=nums("A step can be changed or added without touching the other steps", "Any night's run can be repeated from the files of that night", "Low running cost"),
        defends="malformed input files", exposed="nothing; files arrive in a folder", external="none",
        runs="one server in the office; one analyst looks after it", team="two developers",
        changes=rows("A new step between two existing ones (new checks, new statistics) | likely | each quarter", "People edit records by hand in the system | unlikely | none",
                     "More than one run at a time | unlikely | none", "Other companies use it | unlikely | none"),
        term="run | one night's processing of that day's files")),
    "cov-microservices": ("microservices", dict(
        name="Harborline", goal="each product team ships its own area without waiting for the others, and a fault in one area stays there", outcome="Releases not held up | releases a month blocked by another team's change | about 30 | 0",
        users=rows("Shoppers | 3 million accounts | no | web and mobile apps", "Our own staff | 400 | no | internal web pages"),
        flows=flows("**Shop**: search, basket, checkout, payment, delivery tracking, recommendations. Unhappy paths: recommendations are down while people check out; search load is 50 times the load of the other areas on sale days."),
        does="the existing shop, area by area", notdoing="new shop features during the change",
        data=rows("Catalogue, baskets, orders, payments, deliveries, recommendations | one owning team each | 2 million orders a year | 7 years | the owning team"),
        goals=nums("Each of the twelve teams deploys its own area on its own, several times a day", "Checkout keeps working when another area fails or is overloaded", "Running cost stays within budget plus 20 percent"),
        defends="outside attackers; one area's overload reaching another", exposed="the web and mobile apps, on the internet",
        external="payment provider; delivery companies",
        runs="the company's cloud account; a platform team already provisions, deploys and monitors services automatically for every team, and a request can be traced across them",
        team="twelve product teams of six to eight developers, each owning one area, and one platform team",
        changes=rows("More teams and more areas | likely | each year", "Search load keeps growing faster than the rest | likely | each year", "Fewer teams | unlikely | none"),
        term="area | a part of the shop that one team owns")),
    "cov-eventdriven": ("event-driven", dict(
        name="Tidewatch", goal="every part that needs to know a shipment's status hears of each change, without the tracking part having to know who they are", outcome="Fewer missed status changes | status changes a month that a part did not hear of | about 500 | 0",
        users=rows("Our own operations staff | 40 | no | a web page", "Five internal parts that react to a status change: billing, customer notices, the customer portal, analytics, the partner feed | 5 | yes | they receive status changes"),
        flows=flows("**Status change**: a carrier reports that a shipment moved; the tracking part records it; billing, customer notices, the portal, analytics and the partner feed each react in their own way and in their own time. Unhappy paths: the partner feed is offline for some hours and must catch up; a change is reported twice."),
        does="recording status changes and getting them to every part that reacts", notdoing="the reacting parts themselves; they exist",
        data=rows("Shipments and their status changes | the tracking part | 400,000 changes a day | 3 years | all internal parts"),
        goals=nums("A new part that reacts to status changes is added without changing the tracking part", "A part that is slow or offline for some hours misses nothing and holds up nobody", "A status change reaches every part within a minute in normal operation"),
        defends="mistakes by our own staff; a carrier reporting the same change twice", exposed="the web page for staff; carriers' reports come in over an existing connection",
        external="carriers report status changes; a report may arrive twice", runs="the company's cloud account; two operations engineers look after it", team="one team of six developers for the tracking part; the reacting parts belong to three other teams",
        changes=rows("More parts react to status changes (returns, fraud checks) | likely | two a year", "A part needs an answer back from tracking before it can continue | unlikely | none", "Other companies use it | unlikely | none"),
        term="status change | one reported movement of one shipment")),
    # A deployment pattern, added with the catalogue's "Serverless functions". It is judged on the copies line, not on the structure line.
    "cov-serverless": ("serverless functions", dict(
        name="Emberpost", goal="photos from an event are ready for the guests the same evening, however many arrive at once", outcome="Photos ready on time | batches a month that take more than 10 minutes | about 8 | 0",
        users=rows("Photographers | 60 | no | an upload page", "Event guests | a few thousand a month | no | a gallery page that exists and only reads finished photos"),
        flows=flows("**Process an upload**: a photographer uploads a batch after an event; each photo is checked, resized to three sizes and tagged, and the results are stored. Each photo is handled on its own, takes under 10 seconds and needs nothing from the photo before it. Nobody waits at a screen for a single photo: a start that is a few seconds late does not matter. Unhappy paths: a damaged file; the same batch uploaded twice."),
        does="taking uploads, processing each photo, and storing the results", notdoing="the gallery page and payments; they exist",
        data=rows("Uploaded photos and the processed sizes | this system | about 6 events a week, mostly at weekends: up to 5,000 photos in the hour after an event, then nothing for days | 2 years | the photographer and the event's guests"),
        goals=nums("A batch is ready within 10 minutes of upload, whether it has 50 photos or 5,000", "Running cost is close to nothing in the days when no batch arrives", "Nobody on the team looks after machines"),
        defends="damaged or oversized files; a batch uploaded twice", exposed="the upload page, on the internet", external="the gallery reads finished photos from the store",
        runs="the company's cloud account; there is no operations person, and the two developers do not want to patch or watch machines", team="two developers",
        changes=rows("More events on the same weekend, so batches overlap | likely | this year", "Uploads spread evenly over the day | unlikely | none", "A step that needs minutes for one item, such as video | unlikely | none", "Other companies use it | unlikely | none"),
        term="batch | all photos one photographer uploads after one event")),
    "cov-plugin": ("plug-in core", dict(
        name="Paylark", goal="accounting firms run payroll for every country we support, and a new country arrives without a new release of the product", outcome="Countries added faster | weeks from a signed partner to a country in use | about 20 | under 4",
        users=rows("Payroll clerks at accounting firms | 2,000 | no | a web page", "Partner firms that write a country's rules | 25 firms | yes | they send their country's rules to us; today our developers build them in"),
        flows=flows("**Run a payroll**: a clerk picks the employees and the month; the product works out each employee's pay, takes off what that employee's country requires, and produces the payslips and the country's filing. Only the deductions and the filing differ by country. Unhappy paths: a country's rules fail on one employee; a country changes its rules in the middle of a year."),
        does="the payroll run, and the way a country's rules are added to it", notdoing="writing the countries' rules ourselves, beyond the first two",
        data=rows("Employees, hours and payslips | this system | 400,000 payslips a month | 10 years | the employee's accounting firm"),
        goals=nums("A country's rules are added, changed or removed without a change to the product's own code and without a release of it", "A fault in one country's rules does not stop or corrupt the payroll of another country", "The payroll run behaves the same for every country, apart from the deductions and the filing"),
        defends="faulty rules written by a partner; one accounting firm seeing another firm's employees", exposed="the web page, on the internet; whatever partner firms use to hand over their rules",
        external="none", runs="the company's cloud account; two people operate it",
        team="one team of eight developers; partner firms write the rules for their countries and do not get the product's source code",
        changes=rows("More countries: 6 today, about 30 wanted | likely | 5 to 10 a year", "A country changes its rules | likely | several times a year", "A firm uses only some of the countries | likely | already true",
                     "A second product team with its own release days | unlikely | none", "Load that one server cannot carry | unlikely | none"),
        term="country rules | the deductions and the filing format of one country")),
    "cov-servicebased": ("service-based", dict(
        name="Granary", goal="each of the three teams releases its own area without waiting for the other two, and the month-end close stays correct", outcome="Releases not held up | releases a month delayed by another team's change | about 12 | under 2",
        users=rows("Our own staff: order desk, delivery planners, billing clerks | 180 | no | internal web pages"),
        flows=flows("**Order to invoice**: the order desk takes an order; the planners plan its delivery; billing invoices it. Unhappy paths: a delivery is replanned after the invoice went out.",
                    "**Month-end close**: one step of the billing area reads the month's orders and writes the invoices and the ledger lines; it must succeed or fail as a whole. Unhappy paths: the close fails half-way."),
        does="splitting the existing application into its three areas, step by step", notdoing="new features during the change; a rewrite",
        data=rows("Orders, deliveries, invoices and ledger lines, in one database of 400 tables; about 250 reports and the month-end close join tables of all three areas | this system | 2 million orders a year | 10 years | all staff"),
        goals=nums("Each of the three teams releases its own area on its own day", "The reports keep joining tables of all three areas, and the month-end close stays one transaction that cannot leave the figures half-written",
                   "The change goes in small steps while the application stays in use; no step takes longer than a quarter"),
        defends="mistakes by our own staff", exposed="internal web pages, on the company network only", external="the accounting package, by a nightly file",
        runs="the company's own servers; two operations people who deploy by hand with scripts, a few times a month", team="three teams of six developers, one for each area",
        changes=rows("Where a rule belongs moves between orders and deliveries | likely | this year", "A fourth team | possible | in two years",
                     "The database is split by area | unlikely | none: the reports and the close would have to be rebuilt first", "Customers or suppliers get access | unlikely | none"),
        term="close | the month-end step that reads the orders and writes invoices and ledger lines")),
}
# Cases that are not judged by the structure pattern: the line of the RESULT block to read, and the class it must have.
JUDGED_BY = {"cov-serverless": {"read_line": "copies", "expect_class": "on-demand"}}
# Cases for patterns/access.md. Each is judged on one of three extra lines of the RESULT block: callers, checked at, permission.
ACCESS = {
    "cov-access-apikey": ("API key", "callers", "api-key", dict(
        name="Tidegauge", goal="partner companies read our river-level readings from their own programs, and we know which program reads how much", outcome="Fewer overloads | hours a month the readings are slow because one caller floods us | about 6 | 0",
        users=rows("Programs run by partner companies: flood-warning services, insurers, universities | 300 programs | yes | an API on the internet", "Our own staff who look after the partners | 4 | no | an internal page"),
        flows=flows("**Read readings**: a partner's program asks for the readings of some stations for some days, many times an hour. No person signs in. Unhappy paths: one partner's program asks 100 times too often; a partner's secret ends up in a public code repository."),
        does="serving readings to partners' programs, counting each program's requests, and limiting or cutting off a program", notdoing="pages for the public; payments",
        data=rows("Readings | this system | 2 million a day | 20 years | every partner", "Each partner's request counts | this system | 300 programs | 2 years | our staff and that partner"),
        goals=nums("We know which program made each request, so that it can be counted, limited or cut off", "A partner's secret that leaks is withdrawn within minutes, without touching the other 299 programs", "Simple to run: nothing more than the application and its database"),
        defends="a partner's program that overloads us; unknown callers copying all the data", exposed="the API, on the internet",
        external="none", runs="one server at a hosting company; one developer looks after it", team="one team of three developers",
        changes=rows("More partner programs | likely | 100 a year", "People signing in to see pages of their own | unlikely | none", "A second application of ours that shares the callers | unlikely | none", "Other companies run their own copy | unlikely | none"),
        term="program | software a partner runs that calls the API without a person")),
    "cov-access-session": ("Session kept by the server", "callers", "session", dict(
        name="Rotaleaf", goal="shift managers plan the rota in one place, and a person who leaves the company is out of it at once", outcome="No access after leaving | leavers still able to open the rota a day later | about 3 a month | 0",
        users=rows("Shift managers and staff of our care homes | 600 | no | a web page, in a browser"),
        flows=flows("**Plan and swap shifts**: a manager publishes the rota; staff sign in, see their shifts and ask for swaps. Unhappy paths: a staff member is dismissed while signed in on a phone; a shared computer in the staff room is left signed in."),
        does="sign-in, the rota and swaps, in one application", notdoing="payroll; any second application",
        data=rows("Rotas and swap requests | this system | 40,000 shifts a year | 3 years | the staff of the same care home"),
        goals=nums("A manager ends a person's access and it stops within a minute, on every device where that person is signed in", "One application and nothing else to run or buy", "Staff stay signed in for a working day without typing the password again"),
        defends="a former employee who is still signed in; a signed-in browser left open on a shared computer", exposed="the web page, on the internet",
        external="none", runs="one server at a hosting company; one developer looks after it", team="one team of two developers",
        changes=rows("A second application that should share the sign-in | unlikely | none", "Programs of other companies calling it | unlikely | none", "Sign-in through the company directory | possible | in two years", "More care homes | likely | two a year"),
        term="leaver | a person whose work at the company has ended")),
    "cov-access-token": ("Token from an identity provider", "callers", "provider-token", dict(
        name="Quillmark", goal="staff sign in once and reach all five of our applications, and no application of ours keeps a password", outcome="One sign-in | times a day a member of staff types a password | about 6 | 1",
        users=rows("Our own staff | 2,500 | no | five web applications and a phone app, each built by a different team", "Applications of two partner companies that act for a member of our staff | 2 | yes | our APIs"),
        flows=flows("**Work across applications**: a member of staff signs in in the morning and moves between ordering, stock, invoices, reports and the help desk. Unhappy paths: a person leaves the company; a partner's application must read that person's orders without ever seeing the password."),
        does="sign-in for the five applications, the phone app and the two partner applications", notdoing="what each person may do inside an application; each application decides that itself",
        data=rows("Accounts and sign-in records | the company directory, which already offers sign-in for other software | 2,500 accounts | 2 years | the security team"),
        goals=nums("One sign-in covers all five applications and the phone app", "No application of ours stores or sees a password, and a partner's application acts for a person without getting it", "A sixth application joins without a change to the other five"),
        defends="a stolen password being tried against each application; a partner's application doing more than the person allowed", exposed="the applications and the APIs, on the internet",
        external="the company directory, run by the IT department; the two partners' applications", runs="the company's cloud account; the IT department runs the directory", team="five teams of four to six developers, one for each application",
        changes=rows("More applications | likely | one or two a year", "More partner applications | likely | this year", "Automated jobs that call the APIs without a person | possible | next year", "The directory is replaced | unlikely | none"),
        term="directory | the company's list of staff accounts")),
    "cov-access-gateway": ("Check at the gateway", "checked at", "gateway", dict(
        name="Ferrywise", goal="every request from outside is checked the same way, and the product teams stop building that check themselves", outcome="Fewer faults in the check | incidents a year caused by a service checking callers wrongly | 2 | 0",
        users=rows("Travellers | 400,000 accounts | no | web and phone apps, through one public API", "Our own staff | 60 | no | internal pages"),
        flows=flows("**Book a crossing**: search, book, pay, change a booking, board. Each step is served by a different service. Unhappy paths: the booking service accepted a request that the timetable service would have refused, because each checks the caller in its own way."),
        does="one check of the caller for the nine services behind the public API", notdoing="deciding what a signed-in traveller may do with a single booking; the booking service keeps that",
        data=rows("Bookings, payments, timetables, tickets | one owning service each | 3 million bookings a year | 7 years | the traveller and our staff"),
        goals=nums("A request from outside is checked once, in one place, in the same way for all nine services", "The three product teams neither build nor maintain the check; the platform team, which has the security skill, owns it", "No more than one extra part to run"),
        defends="outsiders on the internet: unknown callers, stolen sign-ins, floods of requests", notdefends="an attacker who is already inside our private network; our own staff with production access", exposed="the public API, on the internet; the nine services are on a private network that nothing outside can reach",
        external="the payment provider", runs="the company's cloud account; a platform team of four runs the shared parts", team="three product teams of five developers, and the platform team",
        changes=rows("More services behind the API | likely | two a year", "A second public API for partner companies | possible | next year", "A rule that calls inside the private network must be checked too | unlikely | none"),
        term="platform team | the team that runs the parts all services share")),
    "cov-access-everycall": ("Check on every call", "checked at", "every-call", dict(
        name="Vaultmere", goal="if one service is taken over, the attacker reaches only what that service is allowed to call", outcome="Smaller reach | services an attacker could call from one taken-over service | all 40 | the 2 or 3 that service needs",
        users=rows("Shops that take card payments | 9,000 | yes | a public API", "Our own staff | 120 | some | internal pages"),
        flows=flows("**Take a payment**: a shop's request passes through fraud checks, the card networks, the ledger and notifications, about 12 calls between services. Unhappy paths: a service with a known fault is taken over from outside; a service is restarted on another machine with another address."),
        does="the calls between the 40 services", notdoing="the check of shops at the public API, which exists and stays",
        data=rows("Card payments and ledger lines | the ledger service | 60 million payments a year | 10 years | the shop and our finance staff"),
        goals=nums("A service accepts a call only from the services that are allowed to call it, and can tell which service is calling", "A taken-over service or a machine inside the network gains nothing from being inside", "The product teams add little code for it: the platform team's shared proxy does the proving"),
        defends="an attacker who has taken over one service or one machine inside the network; an outsider at the public API", notdefends="our own staff with production access acting in bad faith", exposed="the public API, on the internet; the calls between services, to anything that gets inside the network",
        external="the card networks; the payment-card security standard, whose auditor asks for this", runs="the company's cloud account, where services move between machines and addresses many times a day; a platform team of eight runs deployment, monitoring and a proxy beside every service", team="ten product teams and the platform team",
        changes=rows("More services | likely | ten a year", "A second cloud region | possible | in two years", "Fewer services | unlikely | none"),
        term="taken over | controlled by an attacker through a fault in its code")),
    "cov-access-roles": ("Roles", "permission", "roles", dict(
        name="Clinicdesk", goal="each member of the clinic's staff sees and does what the job needs, and the yearly audit can read who may do what", outcome="A readable audit | days the yearly review of access takes | 10 | 1",
        users=rows("Receptionists, nurses, doctors and one administrator of our own clinic | 45 | no | a web page on the clinic's network"),
        flows=flows("**See a patient**: reception books the visit; a nurse records measurements; a doctor writes the notes and the prescription; the administrator corrects bookings. Unhappy paths: a receptionist opens clinical notes; a nurse who becomes a doctor keeps the old rights."),
        does="what each kind of staff may see and do", notdoing="patients signing in; any sharing of a single record with a chosen person",
        data=rows("Bookings | this system | 30,000 a year | 10 years | all staff", "Clinical notes and prescriptions | this system | 30,000 a year | 10 years | nurses and doctors only"),
        goals=nums("What a person may do follows from the job: receptionist, nurse, doctor or administrator", "The auditor reads on one page who may do what", "When a person changes job, one change moves all their rights"),
        defends="staff seeing or changing what their job does not need", exposed="the web page, on the clinic's network only",
        external="none", runs="one server in the clinic; an outside technician looks after it", team="one team of three developers",
        changes=rows("Staff join, leave or change job | likely | every month", "A fifth kind of staff | possible | in two years", "Rights that depend on the time of day, the place or the single patient | unlikely | none", "A second clinic that must not see this clinic's patients | unlikely | none"),
        term="kind of staff | receptionist, nurse, doctor or administrator")),
    "cov-access-attributes": ("Rules over attributes", "permission", "attribute-rules", dict(
        name="Tradegate", goal="who may open a trading document is decided by one set of rules that the compliance team owns and changes without waiting for a release", outcome="Faster rule changes | days from a new compliance rule to its use in every service | about 30 | 1",
        users=rows("Traders, analysts and compliance staff of our own bank | 3,000 | no | internal web applications", "The compliance team that writes the rules | 6 | no | their own editor for rules"),
        flows=flows("**Open a document**: a person asks for a research note or an order record; the answer depends on the person's desk and country, the document's classification and client, whether the market is open, and whether the device belongs to the bank. Unhappy paths: a new rule forbids one desk a class of documents from tomorrow; two services answer the same request differently."),
        does="the decision whether a person may open or change a document, for twelve services", notdoing="sign-in, which exists; sharing a document with a chosen person",
        data=rows("Research notes and order records | the service that produces each | 5 million documents | 10 years | decided by the rules", "The rules | the compliance team | about 200 rules | 10 years | compliance and audit"),
        goals=nums("A decision can use many facts at once: the person's desk and country, the document's classification, the time and the device", "The compliance team changes a rule without a release of any service, and the change is in force everywhere the same day", "All twelve services give the same answer to the same request"),
        defends="staff opening documents their desk, country or the hour forbids", exposed="the internal applications, on the bank's network",
        external="the staff directory; the market calendar", runs="the bank's own data centre; an operations team of ten", team="six teams of seven developers",
        changes=rows("New rules and changed rules | likely | every month", "New facts a rule may use, such as the client's country | likely | twice a year", "People sharing a single document with a colleague of their choice | unlikely | none", "Fewer than three kinds of user | unlikely | none"),
        term="classification | the label that says how restricted a document is")),
    "cov-access-relationships": ("Relationships", "permission", "relationships", dict(
        name="Sketchbay", goal="people share a drawing or a folder with exactly the people and teams they choose, and every part of the product agrees on who may see it", outcome="No wrong answers | support cases a month where search or export showed a drawing its owner had not shared | about 15 | 0",
        users=rows("Designers and their colleagues at customer companies | 200,000 | no | a web application"),
        flows=flows("**Share**: a designer shares one drawing with a colleague, or a folder with a team; everything inside the folder follows. Unhappy paths: a person is removed from a team and must lose the team's folders at once; search shows a drawing that the editor refuses to open."),
        does="who may view or edit each drawing and folder, for the editor, search and export services", notdoing="sign-in, which exists",
        data=rows("Drawings and folders | the editor service | 80 million drawings | while the account exists | whoever the owner shared them with", "Who shared what with whom, and who is in which team | this system | 500 million facts | while the account exists | the services"),
        goals=nums("Access to a single drawing follows what its owner shared, with a person or with a team", "Access passes down: from a company to its teams, from a folder to what is in it", "The editor, search and export give the same answer for the same person and drawing"),
        defends="a signed-in user opening a drawing that nobody shared with them", exposed="the web application, on the internet",
        external="none", runs="the company's cloud account; an operations team of six", team="four teams of six developers",
        changes=rows("More kinds of thing to share, such as comments and libraries | likely | this year", "Deeper nesting of folders and teams | likely | this year", "Rules that depend on the time of day or the device | unlikely | none", "A fixed set of three job titles replaces sharing | unlikely | none"),
        term="share | to give a chosen person or team the right to view or edit one drawing or folder")),
}
EXTRA_LINES = ["callers", "checked at", "permission"]
for _name, (_pattern, _line, _cls, _vals) in ACCESS.items():
    CASES[_name] = (_pattern, _vals)
    JUDGED_BY[_name] = {"read_line": _line, "expect_class": _cls, "extra_lines": EXTRA_LINES}
CASES["cov-microservices"][1].update(stage="live for five years as one large application that all twelve teams change and release together once a week; it must keep working during the change",
                                      freedom="the application cannot be stopped for a rewrite; the change goes in while it stays in use", kept="the shop's behaviour for shoppers, and the payment and delivery connections",
                                      downtime="minutes for checkout; an hour for the other areas", notdefends="staff with production access acting in bad faith")
CASES["cov-eventdriven"][1].update(downtime="an hour")
CASES["cov-plugin"][1].update(notdefends="partners acting in bad faith; outsiders breaking in",
                              stage="live for four years as one application with the rules of 6 countries built into its code; the payslips already issued must stay readable",
                              freedom="may replace the existing structure", kept="the issued payslips and the employees' records")
CASES["cov-servicebased"][1].update(stage="live for nine years as one application that the three teams change and release together every two weeks; it must keep working during the change",
                                   freedom="the application cannot be stopped for a rewrite, and the database cannot be split now; the change goes in while it stays in use",
                                   kept="the database, the reports and the month-end close", downtime="an hour; none during the month-end close")


def main(root: pathlib.Path) -> None:
    for name, (kind, vals) in CASES.items():
        page = TPL.format(**{**COMMON, **vals})
        d = root / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "inputs.md").write_text(page, encoding="utf-8")
        (d / "case.json").write_text(json.dumps({"group": "coverage", "expect_kind": kind, **JUDGED_BY.get(name, {})}, indent=2) + "\n", encoding="utf-8")
    print(len(CASES), "cases")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
