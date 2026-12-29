from demo_topics import ACTIONS, FOCUS

D = "https://safarsync.com"
DEMO = "/book-demo/"
def fig(src, alt, cap, w, h, cls=""):
    return f'<figure class="{cls}"><img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def faq_html(f): return "<h2>Questions</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in f)
CTA = f'<div class="cta"><h2>See it on your own trips</h2><p>A free 20-minute demo on your kind of bookings. Plans from ₹200 a month, priced by the number of users, no setup fee.</p><a class="btn btn-lg" href="{DEMO}">Book a free demo</a></div>'
def money(path, title, desc, h1, answer, sections, faq, name, cat, crumb):
    actions = ACTIONS if path in FOCUS else ""
    body = f'<h1>{h1}</h1><div class="answer"><p>{answer}</p></div>{actions}' + sections + faq_html(faq) + CTA
    ld = [{"@type": "SoftwareApplication", "@id": D + "/#software", "name": "SafarSync", "applicationCategory": "BusinessApplication", "applicationSubCategory": "Travel agency and taxi fleet management software", "operatingSystem": "Web, Android, iOS", "url": D + "/", "description": "Cloud software for Indian taxi operators and travel agencies: bookings, duty slips, drivers, vehicles, GST invoices, payments and khata.", "publisher": {"@id": D + "/#organization"}},
          {"@type": "WebPage", "@id": D + path + "#webpage", "url": D + path, "name": title, "description": desc, "about": {"@id": D + "/#software"}, "inLanguage": "en-IN"},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    return {**({"lastmod": "2026-12-29"} if path in FOCUS else {}), "path": path, "title": title, "description": desc, "crumbs": [("Home", "/")], "crumb_name": crumb, "ld": ld, "body": body, "priority": "0.9"}

def booking_walkthrough():
    # Keep the help screenshots as the single source for the product UI.
    steps = [
        ("route", "Route", "create-booking/06", "Set the pickup and drop",
         "Pickup at Hotel Clarks Amer in Jaipur and drop at Udaipur City Palace",
         "Choose Outstation and set the reporting time. Enter the hotel in Jaipur as the pickup and City Palace in Udaipur as the drop. Confirm the meeting point with the passenger."),
        ("advance", "Advance", "create-booking/09", "Record the ₹2,000 advance",
         "Booking source set to WhatsApp, amount received 2000 and payment method UPI",
         "Enter WhatsApp as the source and UPI as the payment method. Leave the car and driver on <strong>Assign later</strong>. Select <strong>Create booking</strong> to get the booking number, duty slip and advance receipt."),
        ("car", "Car", "assign-car-driver/03", "Check which cars are free",
         "Vehicle selector showing one booked Innova, one in the workshop and a free Ertiga",
         "Open the duty slip and choose <strong>Assign vehicle</strong>. One Innova is booked and the other is in the workshop. The Ertiga is free. Agree on the change of vehicle and fare with the customer before switching."),
        ("driver", "Driver", "assign-car-driver/04", "Assign the driver and share the trip",
         "Driver selector beside the chosen Ertiga with free and booked drivers marked separately",
         "Choose a free driver and save. Once the slip shows <strong>Assigned</strong>, use <strong>Send to driver</strong> to open the trip details in WhatsApp. Review the message before sending it."),
    ]
    panels = []
    for number, (key, label, image, title, alt, description) in enumerate(steps, 1):
        src = f"/img/help/{image}.png"
        checked = " checked" if number == 1 else ""
        panels.append(f"""
<input type="radio" id="trip-{key}" name="trip-step" aria-describedby="trip-{key}-title"{checked}>
<label for="trip-{key}"><span>{number}</span>{label}</label>
<figure class="trip-{key}">
<figcaption><strong id="trip-{key}-title">{title}</strong>{description}</figcaption>
<a class="trip-screen" href="{src}" target="_blank" rel="noopener" aria-label="View full {label.lower()} screen in a new tab">
<span class="screen-detail"><img src="{src}" alt="{alt}" width="1920" height="1140" loading="lazy"></span>
<span class="screen-link">View full screen ↗</span></a>
</figure>""")
    return ('<fieldset class="trip-example"><legend>Explore the four booking screens</legend>'
            + "".join(panels) + '</fieldset>')


P = []
P.append(money("/taxi-booking-software/", "Taxi Booking Software for Operators in India | SafarSync",
 "See a taxi booking from WhatsApp enquiry to invoice. Record an advance, check available cars and drivers, send duty details and track the balance in SafarSync.",
 "Taxi booking software for Indian cab operators",
 "Record a cab booking now and assign the car and driver when your roster is ready. SafarSync keeps the advance receipt, duty slip and final invoice with the booking, so the office can check what the passenger still owes.",
 '''<h2 id="what">One outstation booking from Jaipur to Udaipur</h2>
<p>In this example, a passenger requests a 7 am pickup on WhatsApp and pays a ₹2,000 advance. The passenger wants an Innova, but neither one in the fleet is free. Select a step to explore the booking screens.</p>''' +
 booking_walkthrough() +
 '''<h2 id="allot">What if the passenger needs the original car type?</h2>
<p>Keep the requested category and check with a transporter. On the duty slip choose <strong>Given to Agent/Vendor</strong>, enter the supplier’s car number, driver and mobile, then save. See the <a href="/help/assign-car-driver/">assignment steps</a> and how to <a href="/fleet-management-software-taxi-operators/">manage owned and attached taxis</a>.</p>
<h2 id="after">Where does the ₹2,000 advance go?</h2>
<p>Check the signed <a href="/digital-duty-slip-software/">duty slip</a> for distance, tolls and parking. Open <strong>Generate invoice</strong> on the booking and preview the bill. Check that the booking amount comes off once before sharing the invoice.</p>
<div class="callout"><p><strong>Example balance</strong> · For a final bill of ₹11,329.50, the ₹2,000 already received leaves <strong>₹9,329.50 to collect</strong>. <a href="/help/make-invoice/">See the invoice preview and PDF steps</a>.</p></div>
<h2 id="who">How do you handle other kinds of bookings?</h2>
<ul><li><strong>Airport pickups.</strong> Confirm the terminal, meeting point and flight time before sending the driver. Customers can send the route through your <a href="/customer-booking-link/">booking link</a>.</li>
<li><strong>Local packages.</strong> Compare the hours and kilometres on the <a href="/guides/duty-slip-format/#example">signed trip sheet</a> with the package you quoted.</li>
<li><strong>Weddings and groups.</strong> Add several cars to <a href="/help/create-booking/">one booking</a>. Check each car’s duty slip separately before you share assignments.</li>
<li><strong>Multi-day tours.</strong> Set both dates. Agree on return distance, minimum kilometres and night charges in a <a href="/tools/travel-quote-generator/">written taxi quote</a>.</li></ul>''',
 [("Can I save a taxi booking without assigning a driver?", "Yes. Choose Assign later for the vehicle and driver, then create the booking. When the roster is ready, open the duty slip to assign both."),
  ("Does SafarSync send me passengers?", "No. Your office takes bookings from your own customers or agents. SafarSync helps you assign cars, manage duties and bill those trips."),
  ("Does it work on a phone?", "Yes. The owner and office can use it on the web, Android and iPhone, and drivers use a separate driver app with a mobile number and PIN."),
  ("How much does it cost?", "Plans start from ₹200 a month, priced by the number of users, with no setup fee. A free demo call suggests the right plan for your fleet.")],
 "", "", "Taxi booking software"))

P.append(money("/travel-agency-software/", "Travel Agency Software India for Cab and Tour Bookings | SafarSync",
 "Manage road tours and cab bookings for Indian travel agencies. Share a quote, accept enquiries, assign a vendor’s car and track advances and agent balances.",
 "Travel agency software for cab bookings and road tours in India",
 "SafarSync helps travel agencies handle direct enquiries and trips booked by agents. Agree on a fare, record the booking and advance, assign your own car or a vendor’s, then check the signed duty slip before raising the invoice.",
 '''<h2 id="what">An agent needs a car for a two-day tour</h2>
<p>The passenger will travel, the agent will pay, and a local vendor will supply the car. Keep those roles separate from the first quote.</p>
<ol><li><strong>Quote the itinerary.</strong> Confirm both travel dates, the return distance, driver allowance and exclusions. Try the <a href="/tools/travel-quote-generator/">free travel quote generator</a>.</li>
<li><strong>Book against the agent.</strong> Choose the agent under Agent/Vendor, enter the passenger’s details and record the advance. See <a href="/help/create-booking/">how to create a booking</a>.</li>
<li><strong>Assign the vendor’s car.</strong> On the duty slip choose Given to Agent/Vendor and record the vehicle, driver and phone number. Check the <a href="/fleet-management-software-taxi-operators/">fleet assignment workflow</a>.</li>
<li><strong>Check both balances.</strong> After the trip, compare the signed slip with the agreed fare. Check what the agent still owes you separately from the amount due to the vendor.</li></ol>
<h2 id="request">What changes for a direct booking?</h2>
<p>Share your <a href="/customer-booking-link/">customer booking link</a>. The customer sends a request without installing an app. Check the route and agree on the fare before you <a href="/help/booking-link-accept/">accept and create the booking</a>.</p>''' +
 fig("/img/app/accept.png", "SafarSync request from the customer booking link waiting for acceptance", "Accept a request in one tap.", 2049, 1230) +
 '''<h2 id="money">How does money work with agents and vendors?</h2>
<p>Each agent's and transporter's khata updates by itself from invoices and payments, and payments clear the oldest bills first. You can send a statement as PDF or Excel. Read <a href="/agent-vendor-driver-khata/">how khata works</a>.</p>
<h2 id="ai">Can you run the office from Claude or ChatGPT?</h2>
<p>Yes. SafarSync connects to Claude or ChatGPT so you can ask in plain words, in English or Hinglish: book a car, find who owes you, or get the GST summary. It asks before it changes anything. See the <a href="/ai/">AI assistant</a>.</p>''',
 [("Does SafarSync handle flights and hotels?", "No. It focuses on road travel: cabs, tempo travellers and tours by road, with bookings, duty slips, invoices and khata. It is not an inventory or flight-booking system."),
  ("Can my agents see my other agents' data?", "No. Each company's data is separate, and the AI connector only sees your own company, never another agency."),
  ("Can I import my existing agents and vehicles?", "Yes. The SafarSync team can import agents or vendors, passengers and vehicles when you start. Ask for it on the demo call.")],
 "", "", "Travel agency software"))

P.append(money("/digital-duty-slip-software/", "Digital Duty Slip Software for Taxi Operators | SafarSync",
 "Replace paper duty slips with a digital one: driver's phone adds km, toll, odometer photos and the passenger's signature, and the invoice completes the slip.",
 "Digital duty slip software for taxi and travel operators",
 "A digital duty slip is created with the booking and filled by the driver's phone: start with the odometer photo, add toll, fuel and parking with receipt photos, and end with the passenger's signature. The office sees every car on every day in one list, and the invoice completes the slip by itself.",
 '''<h2 id="what">What is a digital duty slip?</h2>
<p>The same record as the paper slip, filled on the phone. Read the <a href="/guides/duty-slip-format/">duty slip format guide</a> for the fields every slip needs.</p>''' +
 fig("/img/app/duty-slips.png", "SafarSync duty slips list showing cars and status", "Every car on every day in one list.", 2049, 1230) +
 '''<h2 id="flow">How does a duty go from booking to bill?</h2>
<ol><li>A booking creates the duty slip.</li><li>You give it a car and driver.</li><li>The driver starts the trip with the odometer photo.</li><li>Toll, parking and fuel are added with receipt photos.</li><li>The driver ends the trip and gets the passenger's signature.</li><li>The office checks it and raises the invoice, which completes the slip.</li></ol>
<p>Statuses on your list: Need a vehicle, Running, Upcoming and To check. You can send the slip to the driver and passenger on WhatsApp.</p>
<h2 id="paper">What if a driver uses a paper slip?</h2>
<p>The office can finish the duty from the paper. See <a href="/help/complete-duty-office/">finish a duty in the office</a>. For a printable blank, use the <a href="/tools/duty-slip-template/">free duty slip template</a>.</p>''',
 [("Does the driver need a smartphone?", "The driver app runs on a phone. If a driver cannot use it, the office can complete the duty from a paper slip."),
  ("Does it capture the passenger's signature?", "Yes. The driver's phone records the passenger's signature at the end of the trip, with photos of the odometer."),
  ("Can I get a free duty slip format first?", "Yes. The printable duty slip template on this site is free and works without signing up.")],
 "", "", "Duty slip software"))

P.append(money("/driver-app/", "SafarSync Driver App for Taxi Fleets | Login and Duty Slips",
 "Sign in with your mobile number and PIN, open My duties, record trip expenses and collect a passenger signature. See the driver and office setup steps.",
 "SafarSync driver app for taxi operators",
 "Drivers sign in with the mobile number and PIN set up by their office. Open My duties to find the assigned trip, check pickup details and start with an odometer photo. The driver can record expenses and collect the passenger’s signature on the phone.",
 '''<h2 id="driver">How do I log in and find my trip?</h2>
<p>Ask your office to confirm the mobile number on your employee record and set up your phone login. If the trip is missing, ask the dispatcher to check the <a href="/help/assign-car-driver/">driver assigned to the duty slip</a>.</p>
<p><a href="/help/driver-trip/">Follow the driver’s screen-by-screen guide</a> or <a href="/help/add-employee/">set up a driver login as the owner</a>.</p>
<h2>What does a driver see?</h2>
<ul><li>Their own duties, with the car, passenger, pickup and time.</li><li>Leave requests.</li><li>This month's salary.</li></ul>
<p>They never see fares, invoices or khata.</p>''' +
 fig("/img/driver/04-trip-running.png", "SafarSync driver app showing a running trip", "A running trip on the driver's phone.", 600, 1300, "phone") +
 '''<h2 id="trip">How does a driver do a trip?</h2>
<p>Start the trip with the odometer photo. Add toll, parking, fuel and repairs with receipt photos. End the trip with the passenger's signature. Step by step: <a href="/help/driver-trip/">do a trip on the phone</a>.</p>
<h2 id="owner">What does the owner get?</h2>
<p>A dashboard that shows who is on duty now, odometer photos, where each trip started and ended, and every receipt, so the <a href="/digital-duty-slip-software/">duty slip</a> is complete before billing. To add a driver, follow <a href="/help/add-employee/">add a driver and give them the phone app</a>.</p>''',
 [("How does a driver log in?", "With a mobile number and a PIN set by the office."),
  ("Can drivers see what the customer pays?", "No. Drivers see only their own trips, leave and salary, never fares, invoices or khata."),
  ("Does it work on iPhone?", "SafarSync offers Android and iPhone apps for the product. Ask for the driver app for your drivers' phones on the demo call.")],
 "", "", "Driver app"))

P.append(money("/agent-vendor-driver-khata/", "Agent and Vendor Khata Software for Travel Offices | SafarSync",
 "Khata that updates itself: every agent's and transporter's ledger from invoices and payments, oldest bills cleared first, statements in PDF or Excel.",
 "Agent and vendor khata software for taxi and travel offices",
 "In SafarSync every agent's and transporter's khata updates by itself from invoices and payments. Payments clear the oldest bills first, the balance is calculated rather than typed, and you can send a statement as PDF or Excel.",
 '''<h2 id="why">Why does khata go wrong by hand?</h2>
<p>Payments sit in a register or on WhatsApp and never get matched to a bill, and typed balances drift. Read <a href="/guides/agent-vendor-khata/">how khata works and how to reconcile it every month</a>.</p>''' +
 fig("/img/app/khata-statement.png", "SafarSync khata statement for an agent", "A khata statement ready to send.", 2049, 1230) +
 '''<h2 id="how">How does SafarSync keep it?</h2>
<ul><li>Bills come from the trip's invoice.</li><li>Payments clear the oldest bills first.</li><li>See who owes you and record a payment: <a href="/help/record-payment/">step by step</a>.</li><li>Statements as PDF or Excel are safe to send.</li></ul>
<h2 id="reports">Which reports use khata?</h2>
<p>Khata balance (who owes you, whom you owe, last payment, bills pending) and a full account of each agent's or transporter's business. See all in <a href="/features/#money">GST, khata and reports</a>.</p>''',
 [("What is the difference between an agent and a transporter in khata?", "An agent sends you business and usually owes you money. A transporter or vendor supplies a car or driver and is usually owed money by you. Each has a separate ledger."),
  ("Can I send a statement to an agent?", "Yes, as a PDF or an Excel file."),
  ("Is driver salary part of this?", "Driver salary is managed with the driver's leave in the driver app and the office. Khata here means agent and transporter ledgers.")],
 "", "", "Agent and vendor khata"))

P.append(money("/customer-booking-link/", "Customer Booking Link for Taxi and Travel Agencies | SafarSync",
 "Give customers your own booking page with your logo, Call and WhatsApp. No app, no login. Requests arrive in your office and you accept with one tap.",
 "Customer booking link for taxi and travel agencies",
 "The customer booking link is your own page, with your logo and Call and WhatsApp buttons. Customers send a request in three screens on the phone, with no app and no login, and you accept it with one tap. A request is not a confirmed booking until you accept it.",
 '''<h2 id="what">What does the customer do?</h2>
<p>They choose pickup and drop from the map, add stops and night stays, pick the car and the time, and send. Step by step: <a href="/help/booking-link-customer/">what your customer does on the booking link</a>.</p>''' +
 fig("/img/link/01-open.png", "SafarSync customer booking page on a phone", "Your own page, with your logo.", 600, 1300, "phone") +
 '''<h2 id="you">What do you do?</h2>
<p>Check the pickup, stops and date. Agree on the fare by call or WhatsApp before you <a href="/help/booking-link-accept/">accept the request</a>. Then <a href="/taxi-booking-software/">assign a car and driver</a>. To share your page, <a href="/help/booking-link-setup/">get your booking link and QR code</a>.</p>
<h2 id="spam">What about spam?</h2>
<p>Spam is stopped by a human check and limits per number. Share the link or its QR code anywhere: on WhatsApp, Google Business Profile or a car sticker.</p>''',
 [("Does my customer need to install an app?", "No. The booking link works in the phone's browser, with no app and no login."),
  ("Is a request the same as a booking?", "No. A request becomes a booking only when you accept it."),
  ("Can I use my own logo?", "Yes. The booking page shows your logo and your Call and WhatsApp buttons.")],
 "", "", "Customer booking link"))

P.append(money("/gst-invoicing-taxi-travel/", "GST Invoice Software for Taxi and Travel Operators | SafarSync",
 "Make a GST invoice from the trip with CGST and SGST or IGST, the customer's GSTIN, advance taken off, on your letterhead. Plus GST reports for your CA.",
 "GST invoice software for taxi and travel operators",
 "SafarSync makes the GST invoice from the trip, with the advance taken off, CGST and SGST or IGST, and the customer's GSTIN, on your letterhead as a PDF. It also gives your accountant GST reports. Which rate and rules apply to your service is a tax question; this page does not state rates.",
 '''<h2 id="invoice">How is the invoice made?</h2>
<p>When the trip is done, the invoice is made from it, not retyped. Check the charges and share the PDF. Step by step: <a href="/help/make-invoice/">make the invoice for a trip</a>.</p>''' +
 fig("/img/app/invoice-print.png", "SafarSync GST invoice on letterhead", "An invoice on your letterhead.", 2049, 1230) +
 '''<h2 id="reports">Which GST reports can you get?</h2>
<ul><li><strong>GST summary:</strong> month by rate, with taxable value, CGST, SGST, IGST and total, for GSTR-1 and GSTR-3B.</li><li><strong>GST invoices:</strong> every invoice with GSTIN, holder, rate and tax, for the B2B section.</li><li><strong>GST collected by month.</strong></li></ul>''' +
 fig("/img/app/report-gst.png", "SafarSync GST summary report", "The GST summary report.", 2049, 1230) +
 '''<h2 id="rates">Which GST rate applies?</h2>
<p>That depends on the service and its conditions, and the rules change. Read <a href="/guides/gst-invoice-for-taxi-and-travel/">our GST guide for taxi and travel operators</a>, which lists what to check and where, with the official sources. Confirm with your chartered accountant.</p>''',
 [("Does SafarSync decide which GST rate I should charge?", "No. You and your accountant decide the rate that applies to your service. SafarSync applies the rate you set and prints CGST and SGST or IGST on the invoice."),
  ("Can I give my CA the GST data?", "Yes. The GST summary and GST invoices reports can be downloaded for the period you choose."),
  ("Is the invoice on my own letterhead?", "Yes. It is shared as a PDF on your letterhead.")],
 "", "", "GST invoicing"))
PAGES = P
