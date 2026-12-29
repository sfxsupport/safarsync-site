"""Buyer pages for two verified SafarSync fleet workflows."""

D = "https://safarsync.com"
UPDATED = "2026-12-29"


def page(path, title, description, crumb, body):
    return {
        "path": path,
        "title": title,
        "description": description,
        "lastmod": UPDATED,
        "crumbs": [("Home", "/")],
        "crumb_name": crumb,
        "priority": "0.8",
        "ld": [
            {"@type": "WebPage", "@id": D + path + "#webpage", "url": D + path,
             "name": title, "description": description, "inLanguage": "en-IN",
             "about": {"@id": D + "/#software"}},
            {"@type": "SoftwareApplication", "@id": D + "/#software",
             "name": "SafarSync", "url": D + "/",
             "applicationCategory": "BusinessApplication",
             "applicationSubCategory": "Taxi and travel office management software",
             "operatingSystem": "Web, Android, iOS",
             "publisher": {"@id": D + "/#organization"}},
        ],
        "body": body,
    }


CTA = '''<div class="cta"><h2>See it with your own vehicles and trips</h2>
<p>Bring one real booking and one vehicle record to a free 20-minute demo. We will show the fleet, allotment and reminders together.</p>
<a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>'''


PAGES = [
    page(
        "/fleet-management-software-taxi-operators/",
        "Taxi Fleet Management Software for Operators in India | SafarSync",
        "Manage owned and attached taxis, driver allotment, availability, duty slips and vehicle papers in one office. See how SafarSync runs a trip.",
        "Taxi fleet management",
        '''<h1>Taxi fleet management software for owned and attached vehicles</h1>
<div class="answer"><p>SafarSync keeps an Indian taxi operator's vehicles, drivers, bookings and duty slips in one workflow. Add owned or attached cars, check which are free for a trip, assign a driver, and carry the completed duty into billing. It is office software for booked trips, not a GPS telematics device or an Ola-style rider marketplace.</p></div>
<h2 id="problem">The problem: one car, three places to check</h2>
<p>Suppose an airport pickup arrives while an attached Innova is on an outstation duty. The office needs the right car category, an available driver and the attached operator's details before it can confirm anything. A car register, WhatsApp chat and separate invoice sheet make that decision slow and easy to get wrong.</p>
<h2 id="workflow">How the fleet workflow works</h2>
<ol><li><strong>Add the vehicle.</strong> Record its registration, category and whether it is owned or attached to a vendor. Keep its document expiry dates on the vehicle record.</li>
<li><strong>Take the booking.</strong> Enter the passenger, route, time and car category. See the available cars and drivers before assigning one.</li>
<li><strong>Run the duty.</strong> The driver sees their assigned trip and can record odometer readings, tolls and receipts in the <a href="/driver-app/">driver app</a>.</li>
<li><strong>Close the loop.</strong> Review the <a href="/digital-duty-slip-software/">duty slip</a>, make the <a href="/gst-invoicing-taxi-travel/">invoice</a> and track the payment or vendor <a href="/agent-vendor-driver-khata/">khata</a>.</li></ol>
<figure><img src="/img/app/fleet.png" alt="SafarSync fleet screen listing vehicles for a taxi office" width="2049" height="1230" loading="lazy"><figcaption>Vehicle records sit beside bookings and duties in the same office.</figcaption></figure>
<h2 id="owned-attached">Owned cars and attached vehicles</h2>
<p>You can record an attached car against its supplying vendor rather than mixing it with your owned fleet. That distinction matters when you allot a duty and later reconcile what the vendor is owed. For an event needing several cars, <a href="/taxi-booking-software/">one booking can cover multiple vehicles</a>.</p>
<h2 id="documents">Vehicle papers in the fleet record</h2>
<p>Record RC, insurance, permit, All India Permit, fitness, PUC and road-tax dates. SafarSync shows upcoming expiry reminders in the office. Read the <a href="/vehicle-document-expiry-reminders/">document reminder workflow</a> before relying on alerts: the dates must first be entered and kept current by your team.</p>
<h2 id="fit">Who should use it?</h2>
<p>It fits taxi and travel offices running pre-booked local, airport, outstation and event duties across owned and attached vehicles. If you need live GPS hardware tracking, automatic employee route optimisation or a public on-demand rider marketplace, ask about that separately; this page does not claim those features.</p>
<p>To see the actual screens first, <a href="/demo/">watch the product demo</a> or follow <a href="/help/add-vehicle/">how to add a vehicle</a>.</p>
<h2>Common questions</h2>
<details><summary>Can I manage cars supplied by other operators?</summary><p>Yes. Mark a vehicle as attached and link it to the supplying vendor, then manage its duties alongside your owned cars.</p></details>
<details><summary>Does this include a driver app?</summary><p>Yes. Drivers can work through assigned duties on their phone without seeing your fares or khata. See the <a href="/driver-app/">driver app page</a>.</p></details>
<details><summary>Is live GPS hardware tracking included?</summary><p>No such feature is claimed here. The workflow covers vehicle records, availability, duty slips and billing; check your GPS requirement on the demo call.</p></details>''' + CTA,
    ),
    page(
        "/vehicle-document-expiry-reminders/",
        "Vehicle Document Expiry Reminders for Taxi Fleets | SafarSync",
        "Track taxi RC, insurance, permit, fitness, PUC, road tax and driver licence dates. SafarSync shows office reminders before expiry.",
        "Vehicle document reminders",
        '''<h1>Vehicle document expiry reminders for taxi fleets</h1>
<div class="answer"><p>Enter each vehicle's document dates once in SafarSync and the office reminder bell flags upcoming expiries. It covers RC, insurance, permits, fitness, PUC and road tax, plus driver licence dates. Reminders appear 30, 15, 10, 5 and 1 days before a saved expiry date. Your team still needs to enter and update the dates; SafarSync does not claim to fetch them automatically from VAHAN.</p></div>
<h2 id="problem">The problem: a busy fleet can miss one paper</h2>
<p>With five owned cars and ten attached cars, the insurance, PUC and permit dates rarely fall on the same day. A spreadsheet tells you what you typed, but only if somebody opens and checks it. A vehicle record connected to the booking office makes the next renewal visible while the team is already working.</p>
<h2 id="tracked">Which dates can the office track?</h2>
<ul><li><strong>Vehicle:</strong> RC, insurance, permit, All India Permit, AITP authorisation, fitness, PUC and state road tax.</li>
<li><strong>Driver:</strong> driving licence expiry.</li></ul>
<p>Keep the relevant dates on each vehicle or employee record. The reminder names the vehicle or driver, document and expiry date, with a link back to the record. This is an operational checklist; it does not determine which permits or legal requirements apply to your route.</p>
<h2 id="steps">From paper to reminder</h2>
<ol><li>Open the vehicle and enter the dates shown on its current papers. For an attached car, link the supplying vendor as well.</li>
<li>Check the office reminder bell as part of the daily dispatch routine. It shows upcoming document renewals alongside booking and payment reminders.</li>
<li>Renew the document with the relevant provider or authority. Then update the saved expiry date so future reminders use the new one.</li></ol>
<p>For the screen and fields, follow the <a href="/help/add-vehicle/">add a vehicle guide</a>. For the broader vehicle and duty workflow, see <a href="/fleet-management-software-taxi-operators/">taxi fleet management</a>.</p>
<h2 id="limits">What the reminder does and does not do</h2>
<p>The current product calculates reminders from saved dates and shows them inside the office application. It does not verify document validity with a government database or guarantee renewal. Do not assume an SMS or WhatsApp alert is sent: the reminder described here is in the app. Your team remains responsible for checking the original documents and current rules.</p>
<h2>Common questions</h2>
<details><summary>When will a vehicle document appear in reminders?</summary><p>For a saved expiry date, the office reminder appears 30, 15, 10, 5 and 1 days before it expires.</p></details>
<details><summary>Can I track an attached vehicle?</summary><p>Yes. Its record can identify the supplying vendor, so the office knows whom to contact for renewal.</p></details>
<details><summary>Are driver licences included?</summary><p>Yes. Enter the expiry date on the driver's employee record and the office reminder will identify that driver.</p></details>''' + CTA,
    ),
]
