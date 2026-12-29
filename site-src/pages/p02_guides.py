D = "https://safarsync.com"
AU = "Abhay Nama"
def art(path, title, desc, headline, body, faq=None, date="2026-12-04", updated=None):
    ld = [{"@type": "Article", "@id": D + path + "#article", "headline": headline, "description": desc, "url": D + path,
           "datePublished": date, "dateModified": updated or date, "inLanguage": "en-IN",
           "author": {"@type": "Person", "name": AU, "url": "https://sfxsupport.com/about/"},
           "publisher": {"@id": D + "/#organization"}, "mainEntityOfPage": D + path}]
    if faq:
        ld.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    return {"path": path, "title": title, "description": desc, "author": AU, "og_type": "article",
            "crumbs": [("Home", "/"), ("Guides", "/guides/")], "crumb_name": headline, "ld": ld, "lastmod": updated or date, "body": body}

CTA = '<div class="cta"><h2>Want this handled for you?</h2><p>SafarSync does this inside your bookings, duty slips and khata. See it on your own trips in a free 20-minute demo.</p><a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>'
def faq_html(f): return "<h2>Questions</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in f)

F1 = [("Is a duty slip the same as a trip sheet?", "In most Indian taxi and tour offices the two names mean the same thing: the record of one duty that the customer signs. Some offices use trip sheet for the sheet the driver keeps and duty slip for the copy attached to the bill."),
      ("Who signs a duty slip?", "The passenger or the person who booked signs at the end of the duty, after checking the closing km and time. The driver signs too. The signature is what lets you bill the trip without an argument."),
      ("Can a duty slip be digital?", "Yes. A driver app can capture the opening and closing km with photos, tolls and parking with receipts, and the passenger's signature on the phone. SafarSync's driver app does this.")]
F2 = [("What is khata in a taxi or travel business?", "Khata is the running ledger of money between you and one party: an agent, a vendor or a customer. It lists every bill you raised, every payment you received or made, and the balance that is still due."),
      ("How often should a travel office reconcile khata?", "Monthly is a sensible minimum, and weekly for agents who book many trips. Send the statement, ask the agent to confirm the balance or list the trips they dispute, and fix differences before the next month's bills pile on."),
      ("What is the difference between an agent and a vendor khata?", "An agent sends you work, so they usually owe you money. A vendor supplies you a car or service, so you usually owe them. The ledger works the same way; only the direction of the balance differs.")]
F3 = [("What should a travel quote include?", "The route and dates, the vehicle type, what the price covers and what it does not (toll, parking, driver allowance, night halt, extra km), the payment terms, and how long the quote is valid."),
      ("How many km should I quote for an outstation trip?", "Quote the km for the route plus the return or the stated minimum per day, and say clearly how extra km are charged. State your own rule in writing; it should match what you tell the driver."),
      ("Should a quote show GST?", "That depends on how you are registered and on the service you supply. Check the current rate and rule on the official GST portal or with your chartered accountant, then show the tax line your invoice will carry.")]
F4 = [("What should I check first when choosing taxi software?", "Check whether it covers the work you actually do every day: bookings, duty slips, GST invoices and khata. Then check how drivers use it on a phone, who owns your data, and whether you can get your data out."),
      ("Is cloud taxi software safe for my customer data?", "Ask where the data is stored, how often it is backed up, who can see it, and whether each company's data is kept separate from other companies. Ask for the answers in writing."),
      ("How long does it take to start using travel agency software?", "It depends on how much you import. A small office can start with new bookings the same day; moving old agents, vehicles and balances takes longer. Ask the vendor what they import for you.")]

PAGES = [
art("/guides/", "Guides for Taxi and Travel Agency Owners | SafarSync",
    "Practical guides for Indian taxi operators and travel agencies: duty slips, agent khata, quotes and choosing software.", "Guides",
    """<h1>Guides for taxi and travel office owners</h1>
<p>Plain answers to the questions a taxi or travel office asks every week. Each guide says what it is based on, and where a rule depends on you, it sends you to the official source.</p>
<div class="cards">
<a href="/guides/duty-slip-format/"><b>Duty slip format and what to write</b><span>Fields, how to fill one, and a printable template.</span></a>
<a href="/guides/agent-vendor-khata/"><b>Agent and vendor khata</b><span>How the ledger works and how to reconcile it every month.</span></a>
<a href="/guides/gst-invoice-for-taxi-and-travel/"><b>GST invoice: what to check</b><span>Service type, mandatory fields and official sources, without guessing a rate.</span></a>
<a href="/guides/travel-quote-template/"><b>Travel quote template</b><span>What a quote must say, with text you can copy.</span></a>
<a href="/guides/how-to-choose-taxi-travel-software/"><b>How to choose taxi and travel software</b><span>A checklist to compare any vendor, including us.</span></a>
<a href="/tools/travel-quote-generator/"><b>Free travel quote generator</b><span>Make a clean quote and send it on WhatsApp. Runs in your browser.</span></a>
<a href="/tools/duty-slip-template/"><b>Printable duty slip</b><span>Print a blank duty slip or fill it on screen first.</span></a>
</div>""", None),

art("/guides/duty-slip-format/", "Taxi Duty Slip Format with Filled Example and Free PDF | SafarSync",
    "See a filled taxi duty slip example with opening and closing km, times, expenses and signatures. Fill a free trip sheet online and print or save it as a PDF.", "Taxi duty slip format with a filled example",
    """<h1>Taxi duty slip format with a filled example</h1>
<p class="byline">By Abhay Nama · SafarSync · Updated 29 December 2026</p>
<div class="answer"><p>A taxi duty slip records who travelled, the car and driver, pickup and drop times, odometer readings and extra charges. The passenger and driver sign it at the end of the trip. The office uses it to check the bill.</p></div>
<div class="next-step"><a href="/tools/duty-slip-template/">Fill or print a free duty slip</a><a href="/digital-duty-slip-software/">See digital duty slips</a></div>
<h2 id="example">Filled example for a local taxi duty</h2>
<p>Suppose a customer books a local package covering 8 hours and 80 km. These sample readings show what the office needs before billing.</p>
<table><thead><tr><th scope="col">Trip sheet field</th><th scope="col">Example entry</th></tr></thead>
<tbody><tr><td>Slip and date</td><td>DS-014 · 12 June</td></tr>
<tr><td>Duty</td><td>Hotel to client office and back by sedan</td></tr>
<tr><td>Start</td><td>9 am · 24,310 km</td></tr>
<tr><td>Finish</td><td>5 pm · 24,396 km</td></tr>
<tr><td>Distance and time</td><td>86 km in 8 hours</td></tr>
<tr><td>Extras</td><td>Parking receipt attached</td></tr></tbody></table>
<p>The car travelled 6 km beyond the package. Check the <a href="/guides/travel-quote-template/">agreed quote</a> for the extra kilometre rate and whether parking was included. Add the passenger, vehicle and driver details, then have both parties check and sign the slip.</p>

<h2 id="fields">What fields should a duty slip have?</h2>
<p>These fields cover what most offices need to bill a duty without a dispute.</p>
<div class="tblwrap"><table><tr><th>Field</th><th>Why it matters</th></tr>
<tr><td>Duty slip number and date</td><td>Lets you find the slip and keeps numbering in order.</td></tr>
<tr><td>Passenger or company name and phone</td><td>Who to bill and who to call.</td></tr>
<tr><td>Vehicle type and number</td><td>Rate depends on the car type; the number links to the vehicle papers.</td></tr>
<tr><td>Driver name</td><td>Who ran the duty.</td></tr>
<tr><td>Duty type and package</td><td>Local 8 hr / 80 km, airport transfer or outstation decides the rate.</td></tr>
<tr><td>Pickup, drop and stops</td><td>The route that was actually driven.</td></tr>
<tr><td>Start and end time</td><td>Extra hours are billed from these.</td></tr>
<tr><td>Opening and closing km</td><td>Extra km are billed from these. A photo of the odometer removes doubt.</td></tr>
<tr><td>Toll, parking, fuel or other extras</td><td>Charges that go on the bill beyond the package.</td></tr>
<tr><td>Night halt or driver allowance</td><td>Billed separately from the package.</td></tr>
<tr><td>Passenger signature and driver signature</td><td>The proof that the passenger agreed to the numbers.</td></tr></table></div>

<h2 id="fill">How do you fill a duty slip step by step?</h2>
<ol>
<li>Fill the booking details before the car leaves: passenger, vehicle, driver, duty type.</li>
<li>At pickup, the driver writes the opening km and start time.</li>
<li>During the duty, the driver notes tolls and parking and keeps the receipts.</li>
<li>At the end, write the closing km and end time.</li>
<li>Ask the passenger to check the numbers and sign. Get the driver's signature as well.</li>
<li>Return the slip to the office the same day. The office checks it before billing.</li>
</ol>

<h2 id="mistakes">What mistakes cause billing disputes?</h2>
<ul>
<li><strong>Missing opening km.</strong> Without it you cannot prove the extra km.</li>
<li><strong>No signature.</strong> The passenger can later dispute the numbers.</li>
<li><strong>Unwritten extras.</strong> Toll and parking without a receipt are hard to recover.</li>
<li><strong>Lost paper slips.</strong> A slip that never reaches the office is a trip you cannot bill.</li>
</ul>

<h2 id="print">Where can you get a printable duty slip?</h2>
<p>Use the free <a href="/tools/duty-slip-template/">printable duty slip</a>. Enter the readings to calculate distance, then print or choose Save as PDF in the print dialog. Leave the fields empty for a blank copy.</p>

<h2 id="digital">How does SafarSync handle duty slips?</h2>
<p>One booking creates its duty slip automatically. The driver's phone adds the km, toll, fuel and the passenger's signature, with photos, and the invoice completes the slip by itself. If a driver uses a paper slip, the office can <a href="/help/complete-duty-office/">finish the duty in the office</a> from the paper. See how the <a href="/driver-app/">driver app</a> records a trip.</p>
""" + faq_html(F1) + CTA, F1, updated="2026-12-29"),

art("/guides/agent-vendor-khata/", "Agent and Vendor Khata for Travel Offices | SafarSync",
    "How khata (the running ledger) works for taxi and travel agencies, how to reconcile agent and vendor balances every month, and common mistakes.", "Agent and vendor khata: how it works and how to reconcile it",
    """<h1>Agent and vendor khata: how it works and how to reconcile it</h1>
<p class="byline">By Abhay Nama · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Khata is the running ledger between you and one party. Every bill you raise adds to what they owe, every payment reduces it, and the balance at any date is the total of bills minus the total of payments. Reconcile it monthly and send the party a statement to confirm.</p></div>

<h2 id="what">What goes into a khata?</h2>
<ul>
<li><strong>Bills raised:</strong> each invoice for a trip, with date, trip reference and amount.</li>
<li><strong>Payments:</strong> money received or paid, with date, mode (cash, UPI, bank) and reference.</li>
<li><strong>Adjustments:</strong> advances taken at booking, and credit notes for cancelled or corrected bills.</li>
<li><strong>Balance:</strong> bills minus payments and adjustments, as of a date.</li>
</ul>

<h2 id="agent-vs-vendor">What is the difference between an agent and a vendor khata?</h2>
<p>An <strong>agent</strong> sends you trips, so the balance is usually money they owe you. A <strong>vendor</strong> or transporter gives you a car or driver for a trip, so the balance is usually money you owe them. The ledger is built the same way; only the direction of the balance changes.</p>

<h2 id="reconcile">How do you reconcile a khata every month?</h2>
<ol>
<li>Close the month: make sure every completed trip has an invoice.</li>
<li>Export the statement for each agent or vendor with all bills and payments for the period.</li>
<li>Send it with a clear line: "Balance as of 30th is ₹X. Please confirm or tell us which trips differ."</li>
<li>Collect the differences as a short list of trip references, not a general complaint.</li>
<li>Fix real errors with a corrected bill or a credit note, never by editing history.</li>
<li>Apply payments to the oldest bills first so you always know which trips are still unpaid.</li>
</ol>

<h2 id="mistakes">What goes wrong when khata is kept by hand?</h2>
<ul>
<li>Payments are noted in a register or on WhatsApp and never matched to a bill.</li>
<li>The same bill is counted twice, or a cancelled trip stays on the balance.</li>
<li>The balance is typed instead of calculated, so it silently drifts.</li>
<li>Nobody sends statements, so disputes surface months later.</li>
</ul>

<h2 id="safarsync">How does SafarSync keep khata?</h2>
<p>Each agent's and transporter's khata updates by itself from invoices and payments, and payments clear the oldest bills first. You can send a khata statement as PDF or Excel. See <a href="/help/record-payment/">how to see who owes you and record a payment</a> and <a href="/features/#money">GST, khata and reports</a>.</p>
""" + faq_html(F2) + CTA, F2),

art("/guides/travel-quote-template/", "Taxi and Tour Quotation Format for WhatsApp | SafarSync",
    "What a travel or taxi quote must include, with a copy-ready WhatsApp quote template and a free quote generator.", "Travel quote template: what to include and what to send",
    """<h1>Travel quote template: what to include and what to send</h1>
<p class="byline">By Abhay Nama · SafarSync · Updated 29 December 2026</p>
<div class="answer"><p>A travel quote should state the route and dates, the vehicle, the price, what the price covers and does not, the payment terms and how long the quote is valid. Putting extras such as toll, parking and night halt in writing before the trip prevents most price arguments.</p></div>

<div class="next-step"><a href="/tools/travel-quote-generator/">Make a free travel quote</a><a href="#template">Jump to WhatsApp text</a></div>
<h2 id="include">What should a travel quote include?</h2>
<ul>
<li><strong>Route and dates:</strong> pickup, stops, drop and the number of days.</li>
<li><strong>Vehicle:</strong> type and seats, for example an Innova Crysta for six passengers.</li>
<li><strong>Price and basis:</strong> a package price, or a rate per km or per day with the minimum.</li>
<li><strong>Included:</strong> fuel, driver, and whatever else you include.</li>
<li><strong>Not included:</strong> toll, parking, state entry tax, night halt, extra km and extra hours, each with how it is charged.</li>
<li><strong>Payment terms:</strong> advance to confirm, balance on completion.</li>
<li><strong>Validity:</strong> the date until which the price holds.</li>
</ul>

<h2 id="template">What is a copy-ready quote for WhatsApp?</h2>
<p>Replace the brackets and send. Keep it short; people read WhatsApp quotes on a phone.</p>
<div class="callout"><p>Quote for [Customer name]<br>Trip: [From] to [To], [Date] to [Date]<br>Vehicle: [Vehicle type]<br>Price: ₹[Amount] for [package or km]<br>Includes: [fuel, driver, ...]<br>Not included: toll, parking and night halt as per actuals; extra km at ₹[rate]/km<br>To confirm: advance ₹[Amount]<br>Valid till: [Date]</p></div>
<p>Or use the <a href="/tools/travel-quote-generator/">free travel quote generator</a>, which builds this for you in your browser.</p>

<h2 id="tax">Should the quote show GST?</h2>
<p>That depends on how you are registered and on the service you supply, so check the current rule on the <a href="https://www.gst.gov.in/" rel="noopener">official GST portal</a> or with your chartered accountant. Whatever tax line your invoice will carry, show it on the quote, so the customer is not surprised later.</p>

<h2 id="after">What happens after the customer says yes?</h2>
<p>For a direct customer, <a href="/taxi-booking-software/">record the cab booking and advance</a>. If an agent is paying, <a href="/travel-agency-software/">book against the agent’s account</a> and keep the traveller as the passenger. In SafarSync, <a href="/help/create-booking/">one form creates the booking, its duty slip and the receipt</a>.</p>
""" + faq_html(F3) + CTA, F3, updated="2026-12-29"),

art("/guides/how-to-choose-taxi-travel-software/", "How to Choose Taxi and Travel Agency Software | SafarSync",
    "A practical checklist for choosing taxi and travel agency software in India: features, driver app, GST, data ownership, support and questions to ask any vendor.", "How to choose taxi and travel agency software",
    """<h1>How to choose taxi and travel agency software</h1>
<p class="byline">By Abhay Nama · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Choose software by whether it covers your daily work: bookings, duty slips, GST invoices and khata. Then test how your drivers use it on a phone, check who owns your data and whether you can export it, and ask for a trial on your own trips before you pay.</p></div>
<p>This checklist works for any vendor, including us. We built SafarSync, so weigh our answers the same way you weigh everyone else's.</p>

<h2 id="work">Does it cover the work you do every day?</h2>
<ul>
<li>Create a booking in a few minutes, with returning passengers saved.</li>
<li>See free and busy cars and drivers so nothing is double booked.</li>
<li>Duty slips linked to the booking, with km, toll and signature.</li>
<li>A GST invoice made from the trip, not retyped.</li>
<li>Agent and vendor khata that updates itself.</li>
<li>Reports your accountant can use.</li>
</ul>

<h2 id="drivers">Will your drivers actually use it?</h2>
<p>Ask for a trial with two real drivers. A driver app should work on an ordinary Android phone, ask for very little typing, and show a driver only their own trips, not fares or khata.</p>

<h2 id="data">Who owns your data, and can you take it out?</h2>
<ul>
<li>Can you export bookings, invoices and khata to Excel or PDF at any time?</li>
<li>How often is data backed up, and can they show you?</li>
<li>Is each company's data kept separate from every other company's?</li>
</ul>

<h2 id="price">How should you compare pricing?</h2>
<p>Vendors price by booking, by vehicle, by user or by plan. Add up your own month: number of bookings, vehicles and staff. Compare the total, including any setup fee, driver app fee and per-booking charge. Ask what happens to the price when you grow.</p>

<h2 id="support">What support do you get?</h2>
<p>Ask who answers when something breaks, in which language, and how fast. Ask whether they help you import your agents, vehicles and old balances.</p>

<h2 id="trial">How do you run a fair trial?</h2>
<ol>
<li>Pick one week of real trips.</li>
<li>Enter them end to end: booking, car and driver, duty slip, invoice, payment.</li>
<li>Ask your accountant to look at the GST report.</li>
<li>Count the minutes it took against how you work today.</li>
</ol>
<p>You can see SafarSync's full flow in the <a href="/demo/">live demo</a>, and every step in the <a href="/help/">help centre</a>.</p>
""" + faq_html(F4) + CTA, F4),
]

PAGES[0].update({"crumbs": [("Home", "/")], "crumb_name": "Guides", "ld": [], "og_type": "website", "author": "SafarSync", "priority": "0.8"})
