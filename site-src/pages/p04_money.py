D = "https://safarsync.com"
DEMO = "https://travel-manager.sfxsupport.com/welcome#demo"
def fig(src, alt, cap, w, h, cls=""):
    return f'<figure class="{cls}"><img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
def faq_html(f): return "<h2>Questions</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in f)
CTA = f'<div class="cta"><h2>See it on your own trips</h2><p>A free 20-minute demo on your kind of bookings. Plans from ₹200 a month, priced by the number of users, no setup fee.</p><a class="btn btn-lg" href="{DEMO}" rel="noopener">Book a free demo</a></div>'
def money(path, title, desc, h1, answer, sections, faq, name, cat, crumb):
    body = f'<h1>{h1}</h1><div class="answer"><p>{answer}</p></div>' + sections + faq_html(faq) + CTA
    ld = [{"@type": "SoftwareApplication", "@id": D + "/#software", "name": "SafarSync", "applicationCategory": "BusinessApplication", "applicationSubCategory": "Travel agency and taxi fleet management software", "operatingSystem": "Web, Android, iOS", "url": D + "/", "description": "Cloud software for Indian taxi operators and travel agencies: bookings, duty slips, drivers, vehicles, GST invoices, payments and khata.", "publisher": {"@id": D + "/#organization"}},
          {"@type": "WebPage", "@id": D + path + "#webpage", "url": D + path, "name": title, "description": desc, "about": {"@id": D + "/#software"}, "inLanguage": "en-IN"},
          {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    return {"path": path, "title": title, "description": desc, "crumbs": [("Home", "/")], "crumb_name": crumb, "ld": ld, "body": body, "priority": "0.9"}

P = []
P.append(money("/taxi-booking-software/", "Taxi Booking Software for Operators in India | SafarSync",
 "Back-office taxi booking software for Indian operators: bookings, car and driver allotment, duty slips, GST invoices and khata. Plans from ₹200 a month.",
 "Taxi booking software for Indian taxi operators",
 "SafarSync is the back-office system for a taxi operator: take a booking, give it a car and driver, get the duty slip filled by the driver's phone, then raise the GST invoice and track the khata. It is for booked duties such as local, airport and outstation, not a rider app like Ola or Uber.",
 '''<h2 id="what">What does taxi booking software do for an operator?</h2>
<p>It replaces the register, the WhatsApp threads and the Excel sheet with one system. A booking is made in one form with the passenger, trip, car and advance. One save creates the booking, its duty slip and the receipt.</p>
<ul><li>Returning passengers are picked from a list, never typed again.</li><li>Your rate appears when you choose the car type.</li><li>Free cars and drivers show in green, so nothing is double booked.</li><li>Weddings and events: many cars on one booking.</li></ul>''' +
 fig("/img/app/new-booking.png", "SafarSync new booking form with passenger, trip, car and advance", "A booking in one form.", 2049, 1230) +
 '''<h2 id="allot">How do you give a car and driver to a trip?</h2>
<p>Pick a free car and driver from the booking. The driver gets the duty on the phone and your list shows every car on every day. Step by step: <a href="/help/assign-car-driver/">give a car and driver to a trip</a>.</p>''' +
 fig("/img/app/free-cars.png", "SafarSync list of free cars and drivers for a trip", "Free cars and drivers at a glance.", 2049, 1230) +
 '''<h2 id="after">What happens after the trip?</h2>
<p>The driver's phone adds km, toll and the passenger's signature to the <a href="/digital-duty-slip-software/">duty slip</a>. The <a href="/gst-invoicing-taxi-travel/">GST invoice</a> is made from the trip, with the advance taken off, and the <a href="/agent-vendor-driver-khata/">khata</a> updates by itself.</p>
<h2 id="who">Who is it for?</h2>
<p>Taxi operators, fleet owners with their own and attached vehicles, and travel agencies that run cabs. If you also take bookings from customers directly, give them your own <a href="/customer-booking-link/">booking link</a>.</p>''',
 [("Is SafarSync a ride-hailing app like Ola or Uber?", "No. It is back-office software for operators who run booked duties: you take the booking, allot the car and driver, and bill the customer or agent. It does not match random riders with nearby cars."),
  ("Does it work on a phone?", "Yes. The owner and office can use it on the web, Android and iPhone, and drivers use a separate driver app with a mobile number and PIN."),
  ("How much does it cost?", "Plans start from ₹200 a month, priced by the number of users, with no setup fee. A free demo call suggests the right plan for your fleet.")],
 "", "", "Taxi booking software"))

P.append(money("/travel-agency-software/", "Travel Agency and Tour Operator Software India | SafarSync",
 "Software for Indian travel agencies and tour operators who run cabs: customer booking link, bookings, duty slips, agent and vendor khata, GST invoices.",
 "Travel agency software for tour operators who run cabs",
 "SafarSync is for travel agencies that book and run cars and tours for customers and agents: take the request, allot a car and driver, track advances, bill with GST and keep each agent's and vendor's khata. It focuses on road travel and cab operations, not flights and hotel inventory.",
 '''<h2 id="what">What does a travel agency need from software?</h2>
<ul><li>A fast way to take enquiries and turn them into bookings.</li><li>Cars and drivers, yours and attached, allotted without clashes.</li><li>Money tracked per agent and per vendor.</li><li>A GST invoice that follows from the trip.</li></ul>
<h2 id="request">How do customers send requests?</h2>
<p>Give customers your own booking link with your logo, Call and WhatsApp buttons. It has three screens on the phone, with no app and no login. Requests arrive with a red count, and by email or WhatsApp, and you accept with one tap. See <a href="/customer-booking-link/">the customer booking link</a>.</p>''' +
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

P.append(money("/driver-app/", "Driver App for Taxi Operators: Trips, Duty Slips, Salary | SafarSync",
 "A driver app for taxi fleets: start trips with an odometer photo, add toll and fuel with receipts, take the passenger's signature, see leave and salary.",
 "Driver app for taxi operators",
 "The SafarSync driver app lets each driver sign in with a mobile number and PIN and see only their own trips, leave and salary. They start a trip with an odometer photo, add toll, parking and fuel with receipt photos, and end it with a signature. They never see fares, invoices or khata.",
 '''<h2 id="driver">What does a driver see?</h2>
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
<p>Requests arrive with a red count, and by email or WhatsApp. You check and accept with one tap: <a href="/help/booking-link-accept/">accept a request</a>. To get your link and QR code: <a href="/help/booking-link-setup/">get your own booking link</a>.</p>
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
