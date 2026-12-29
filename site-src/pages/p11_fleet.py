"""Buyer pages for two verified SafarSync fleet workflows."""

from demo_topics import ACTIONS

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
        "body": body.replace("</p></div>", "</p></div>" + ACTIONS, 1),
    }


CTA = '''<div class="cta"><h2>Walk through a sample fleet</h2>
<p>See how to add a vehicle, find an available driver and check upcoming renewals in a free 20-minute demo. You can leave your customer and vehicle records at the office.</p>
<a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>'''


PAGES = [
    page(
        "/fleet-management-software-taxi-operators/",
        "Taxi Fleet Management Software for Operators in India | SafarSync",
        "Manage owned and attached taxis, driver allotment, availability, duty slips and vehicle papers in one office. See how SafarSync runs a trip.",
        "Taxi fleet management",
        '''<h1>Taxi fleet management software for owned and attached vehicles</h1>
<div class="answer"><p>Check which cars and drivers are free for a booking, assign a duty and review the signed slip before billing. SafarSync lets your office manage its own taxis and cars supplied by other operators.</p></div>
<h2 id="problem">An airport pickup overlaps an outstation trip</h2>
<p>Suppose an airport pickup needs a sedan while your usual car is on an outstation duty. Open the booking’s duty slip and choose <strong>Assign vehicle</strong>. A green dot marks a free car. Check the driver separately, since a driver can be on leave even when the car is free.</p>
<p>If a transporter covers the pickup, choose <strong>Given to Agent/Vendor</strong> and enter the car number, driver and mobile. Save the assignment before sharing details with the passenger. See the <a href="/help/assign-car-driver/">assignment screens</a>.</p>
<h2 id="workflow">From fleet register to invoice</h2>
<ol><li><strong>Add the vehicle.</strong> Record its registration, category and whether it is owned or attached to a vendor. Keep its document expiry dates on the vehicle record.</li>
<li><strong>Take the booking.</strong> Enter the passenger, route, time and car category. See the available cars and drivers before assigning one.</li>
<li><strong>Run the duty.</strong> The driver sees their assigned trip and can record odometer readings, tolls and receipts in the <a href="/driver-app/">driver app</a>.</li>
<li><strong>Check the bill.</strong> Review the <a href="/digital-duty-slip-software/">duty slip</a>, make the <a href="/gst-invoicing-taxi-travel/">invoice</a> and track the payment or vendor <a href="/agent-vendor-driver-khata/">khata</a>.</li></ol>
<figure><img src="/img/app/fleet.png" alt="SafarSync fleet screen listing vehicles for a taxi office" width="2049" height="1230" loading="lazy"><figcaption>Vehicle records sit beside bookings and duties in the same office.</figcaption></figure>
<h2 id="owned-attached">Owned cars and attached vehicles</h2>
<p>You can record an attached car against its supplying vendor rather than mixing it with your owned fleet. That distinction matters when you allot a duty and later reconcile what the vendor is owed. For an event needing several cars, <a href="/taxi-booking-software/">one booking can cover multiple vehicles</a>.</p>
<h2 id="documents">Vehicle papers in the fleet record</h2>
<p>Record RC, insurance, permit, fitness and PUC dates. SafarSync shows upcoming expiry reminders in the office. Read the <a href="/vehicle-document-expiry-reminders/">document reminder workflow</a> before relying on alerts: the dates must first be entered and kept current by your team.</p>
<h2 id="fit">Who should use it?</h2>
<p>It fits taxi and travel offices running pre-booked local, airport, outstation and event duties across owned and attached vehicles. The office checks scheduled duties and trip records here. Ask about any separate GPS hardware requirements during the demo.</p>
<p>To see the actual screens first, <a href="/demo/">watch the product demo</a> or follow <a href="/help/add-vehicle/">how to add a vehicle</a>.</p>
<h2>Common questions</h2>
<details><summary>Can I manage cars supplied by other operators?</summary><p>Yes. Mark a vehicle as attached and link it to the supplying vendor, then manage its duties alongside your owned cars.</p></details>
<details><summary>Does this include a driver app?</summary><p>Yes. Drivers can work through assigned duties on their phone without seeing your fares or khata. See the <a href="/driver-app/">driver app page</a>.</p></details>
<details><summary>How can I check vehicle availability before assigning a driver?</summary><p>Open the duty slip and choose Assign vehicle. Check the free and booked cars, then check driver availability for that trip.</p></details>''' + CTA,
    ),
    page(
        "/vehicle-document-expiry-reminders/",
        "Vehicle Document Expiry Reminders for Taxi Fleets | SafarSync",
        "Track RC, insurance, permit, fitness, PUC and driver licence expiry dates for your taxi fleet. See where to enter each date and how to update it after renewal.",
        "Vehicle document reminders",
        '''<h1>Vehicle document expiry reminders for taxi fleets</h1>
<div class="answer"><p>Save the expiry dates for each taxi’s RC, insurance, permit, fitness certificate and PUC in SafarSync. Add the driver’s licence expiry to their employee record. Your office gets reminders before the recorded dates and can check upcoming vehicle renewals in the document expiry report.</p></div>
<h2 id="tracked">Where to enter each expiry date</h2>
<ol><li>Open <strong>Vehicles &amp; rates</strong> and select the car or <a href="/help/add-vehicle/">add a vehicle</a>. Match the registration number to its papers.</li>
<li>Copy the expiry date from each current document into the matching field. Check the year before saving, especially if the document shows both issue and expiry dates.</li>
<li>For a driver, open the <a href="/help/add-employee/">employee record</a> and enter the licence number and expiry date. A change of car does not change which employee holds the licence.</li></ol>
<h2 id="steps">A renewal checklist for the dispatch desk</h2>
<p>Start with the <a href="/features/#reports">vehicle document expiry report</a>. For each upcoming renewal, check who holds the current paper and who will follow up. For an attached taxi, confirm the renewal with the supplying operator.</p>
<div class="callout"><p><strong>Example</strong> · An attached sedan’s insurance expires during a proposed outstation booking. Ask the vendor for updated proof before confirming the car. If it is still pending, <a href="/help/assign-car-driver/">check another car and driver</a> for the trip.</p></div>
<h2 id="limits">What happens after renewal?</h2>
<p>Check the replacement paper against the vehicle or driver, update the saved date and review the record again. A reminder depends on the date your team entered. Check the original document before dispatch and ask the relevant authority about route requirements.</p>
<p>See how <a href="/fleet-management-software-taxi-operators/">fleet management for taxi operators</a> connects these records to assignments and duty slips.</p>
<h2>Common questions</h2>
<details><summary>Can I use this for attached vehicles?</summary><p>Yes. Keep the supplier with the vehicle record so the office knows whom to contact.</p></details>
<details><summary>Why is a renewed document still showing the old date?</summary><p>Check that you saved the new expiry against the correct registration number. For a driving licence, check the employee record instead.</p></details>''' + CTA,
    ),
]
