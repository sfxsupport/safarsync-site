D = "https://safarsync.com"
DEMO = "https://travel-manager.sfxsupport.com/welcome#demo"
rows = [("Take a booking", "Read the enquiry, ask what is missing (pickup, drop, date, car, phone), check which cars are free, quote, note it in a register or Excel.", "8 to 12", "10", "One form: pick the passenger, set the trip, car and advance. The rate appears when you choose the car type. One save creates the booking, its duty slip and the receipt (10 steps in the guide).", "2"),
        ("Give a car and driver", "Check Excel or the register for a free car and driver, call the driver, confirm, tell the passenger.", "5 to 8", "6", "Free cars and drivers are shown in green; pick one and the duty goes to the driver's phone (6 steps in the guide).", "1"),
        ("Duty slip", "Write the slip, hand it to the driver, chase km and toll afterwards, enter them in the register.", "8 to 12", "10", "The slip exists from the booking and the driver's phone adds km, toll and the signature. The office checks the ones in the To check list.", "2"),
        ("GST invoice", "Add up km, hours, toll and extras, split the tax, take off the advance, type the invoice, make a PDF, send it.", "12 to 18", "15", "The invoice is made from the trip with the advance taken off; check the charges and share the PDF (7 steps in the guide).", "2"),
        ("Payment and khata", "Find the bills, tick them off, work out the balance. This is the share per trip, not a full month-end.", "4 to 8", "6", "Record the payment; it clears the oldest bills first and the khata updates itself (7 steps in the guide for a payment).", "1")]
trs = "".join(f"<tr><td><strong>{a}</strong><br>{b}</td><td>{c} min</td><td><strong>{d} min</strong></td><td>{e}</td><td><strong>{f} min</strong></td></tr>" for a, b, c, d, e, f in rows)
body = f"""
<h1>How we estimated the time SafarSync saves</h1>
<p class="byline">By Abhay Nama · SafarSync · 4 December 2026</p>
<div class="answer"><p>We estimate about 47 office minutes per trip for a small office that works from WhatsApp, Excel, a register and paper slips, and about 8 minutes with SafarSync. This is our estimate from the steps involved, not a measured study. On a demo we time your own trips instead.</p></div>

<h2 id="what">What is this a number for?</h2>
<p>Office minutes per trip for five jobs every taxi or travel office does: take the booking, give a car and driver, handle the duty slip, make the GST invoice, and handle payment and khata. It does not count driving time, and it is for a small office with one or two people doing the paperwork.</p>

<h2 id="table">The estimate, job by job</h2>
<div class="tblwrap"><table><tr><th>Job</th><th>Manual range</th><th>Manual value we use</th><th>With SafarSync</th><th>SafarSync value we use</th></tr>{trs}
<tr><td><strong>Total per trip</strong></td><td>37 to 58 min</td><td><strong>47 min</strong></td><td></td><td><strong>8 min</strong></td></tr></table></div>
<p>The manual value is the middle of our range for each job. The SafarSync values come from how many steps each job takes in our <a href="/help/">help guides</a>, and a minute or two for a person to do them.</p>

<h2 id="honest">What this estimate is not</h2>
<ul>
<li><strong>Not a customer study.</strong> We have not timed a set of offices before and after. The manual ranges are our judgement of how these jobs go in a small office.</li>
<li><strong>Your office can be faster or slower.</strong> An experienced person with a clean Excel sheet can beat our manual values. A busy office with many agents can be slower.</li>
<li><strong>Learning time is not included.</strong> The first week with any new system is slower.</li>
</ul>

<h2 id="calculator">How does the calculator on the home page work?</h2>
<p>It multiplies the minutes saved per trip (47 minus 8) by your trips a month, adds 450 minutes a month for month-end work with your accountant (about a working day) and 10 minutes per driver for salaries, then values the hours at ₹150 an hour. All three of those, 450 minutes, 10 minutes and ₹150, are our assumptions. Change them for your office.</p>

<h2 id="measure">How can you check it for your office?</h2>
<ol>
<li>Time yourself on ten real trips this week: from the enquiry to the paid invoice.</li>
<li>Put the five job times in the table above in place of ours.</li>
<li>Or book a demo: we time your own trips on a live copy.</li>
</ol>
<div class="cta"><h2>Time your own trips with us</h2><p>A free 20-minute demo on your kind of bookings.</p><a class="btn btn-lg" href="{DEMO}" rel="noopener">Book a free demo</a></div>
"""
PAGE = {"path": "/time-saved/", "title": "How We Estimated the Time SafarSync Saves | SafarSync",
        "description": "The assumptions behind our estimate of office minutes per trip, job by job, what it is not, and how to time your own trips.",
        "crumbs": [("Home", "/")], "crumb_name": "How we estimated the time saved", "priority": "0.5", "author": "Abhay Nama",
        "ld": [{"@type": "Article", "headline": "How we estimated the time SafarSync saves", "datePublished": "2026-12-04", "dateModified": "2026-12-04", "author": {"@type": "Person", "name": "Abhay Nama"}, "publisher": {"@id": D + "/#organization"}, "mainEntityOfPage": D + "/time-saved/"}],
        "body": body}
