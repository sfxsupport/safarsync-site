D = "https://safarsync.com"
AU = "Abhay Nama"
GBP_SAB = "https://support.google.com/business/answer/9157481"
GBP_VID = "https://support.google.com/business/answer/14271705"
GBP_HELP = "https://support.google.com/business"
ADS_GEO = "https://support.google.com/google-ads/answer/1722122"
ADS_HELP = "https://support.google.com/google-ads"
WA_BIZ = "https://business.whatsapp.com/products/business-app"
WA_FAQ = "https://faq.whatsapp.com"
META_HELP = "https://www.facebook.com/business/help"

CTA = ('<div class="cta"><h2>Bookings aa gayi? Ab unhe sambhalna aasaan banao.</h2><p>SafarSync keeps bookings, duty slips, GST invoices and khata in one place, so more enquiries do not '
       'mean more chaos. See it on your own trips in a free 20-minute demo.</p><a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>')


def faq_html(f):
    return "<h2>Questions</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in f)


def art(path, title, desc, headline, body, faq=None, date="2026-12-04"):
    ld = [{"@type": "Article", "@id": D + path + "#article", "headline": headline, "description": desc, "url": D + path,
           "datePublished": date, "dateModified": date, "inLanguage": "en-IN",
           "author": {"@type": "Person", "name": AU, "url": "https://sfxsupport.com/about/"},
           "publisher": {"@id": D + "/#organization"}, "mainEntityOfPage": D + path}]
    if faq:
        ld.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    return {"path": path, "title": title, "description": desc, "author": AU, "og_type": "article",
            "crumbs": [("Home", "/"), ("Growth", "/growth/")], "crumb_name": headline, "ld": ld, "lastmod": date,
            "body": body + (faq_html(faq) if faq else "") + CTA}


def src(*pairs):
    return "<h2>Sources</h2><ul>" + "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in pairs) + "</ul>"


NOTE = '<div class="callout"><p>We do not promise rankings, leads or bookings. Platform rules and features change, so check the official page linked here before you act.</p></div>'

# ---------------------------------------------------------------- hub
HUB_BODY = f'''<h1>Grow your taxi or travel business: get bookings, convert them, manage them</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>A small taxi or tour operator gets steady bookings from four places: Google Maps, WhatsApp, paid ads and repeat or agent business. These guides show how to set each one up, how to turn enquiries into confirmed trips, and how to run the work without a mess. Each guide links the official help pages it relies on, and most include a template, checklist or calculator.</p></div>
<h2>Start here</h2>
<div class="cards">
<a href="/growth/get-direct-taxi-bookings/"><b>Get direct bookings: the 30-day plan</b><span>Which channel first, in what order, for 1 to 20 vehicles.</span></a>
<a href="/growth/google-business-profile-for-taxi-travel/"><b>Google Business Profile for taxi and travel</b><span>Show up on Maps without risking a suspension.</span></a>
<a href="/growth/google-reviews-whatsapp-script/"><b>Get more Google reviews</b><span>A Hinglish WhatsApp message and a printable QR card idea.</span></a>
<a href="/growth/whatsapp-business-for-taxi-travel/"><b>WhatsApp Business for taxi and travel</b><span>Catalog, labels and quick replies that save typing.</span></a>
<a href="/growth/google-ads-for-taxi-travel/"><b>Google Ads for taxi and travel</b><span>Search ads with call assets, location settings, negative keywords.</span></a>
<a href="/growth/meta-ads-click-to-whatsapp-travel/"><b>Facebook and Instagram ads to WhatsApp</b><span>How a click-to-WhatsApp ad works and what to test.</span></a>
<a href="/tools/ad-break-even-calculator/"><b>Ad break-even calculator</b><span>How much can one lead cost before you lose money?</span></a>
<a href="/tools/travel-quote-generator/"><b>Quote generator</b><span>A clear quote you can send on WhatsApp in a minute.</span></a>
</div>
<h2>After the booking: run it without chaos</h2>
<ul><li><a href="/taxi-booking-software/">Taxi booking software</a>: assign car and driver in one screen.</li>
<li><a href="/digital-duty-slip-software/">Digital duty slips</a> and the <a href="/guides/duty-slip-format/">duty slip format</a>.</li>
<li><a href="/gst-invoicing-taxi-travel/">GST invoicing</a> and <a href="/agent-vendor-driver-khata/">agent and vendor khata</a>.</li>
<li><a href="/time-saved/">How much time does this save?</a> An honest estimate with the method shown.</li></ul>
{NOTE}
<div class="cta"><h2>Want the back office handled too?</h2><p>More bookings only help if you can serve them well. Book a free demo and we will time your own trips.</p><a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>'''

HUB = {"path": "/growth/", "title": "Grow a Taxi or Travel Business in India | SafarSync Growth Guides",
       "description": "Practical guides for taxi and tour operators: Google Maps, WhatsApp, Google and Meta ads, reviews, quotes, and running bookings without chaos.",
       "author": "SafarSync", "crumbs": [("Home", "/")], "crumb_name": "Growth", "priority": "0.8", "lastmod": "2026-12-04",
       "ld": [{"@type": "CollectionPage", "@id": D + "/growth/#page", "url": D + "/growth/", "name": "Grow a taxi or travel business", "isPartOf": {"@id": D + "/#website"}, "inLanguage": "en-IN"}],
       "body": HUB_BODY}

# ---------------------------------------------------------------- 30 day plan
P1_F = [("Which channel should a new taxi operator start with?", "Start with Google Business Profile and WhatsApp Business. Both are free to set up and both put you where a local customer already looks. The set-up takes a day or two; Google's verification can take longer. Add paid ads only after you can answer an enquiry within minutes."),
        ("How many bookings will this bring?", "We cannot say, and anyone who gives you a number without knowing your city, vehicles and rates is guessing. Track your own enquiries for 30 days and use that as your baseline."),
        ("Do I need a website?", "Not for Maps and WhatsApp: a Google Business Profile, a WhatsApp number and a clear rate card are enough to start. Before you run Google search ads, add a simple page with your service, area and phone number. A booking link of your own helps once repeat customers and agents ask for it.")]
P1 = f'''<h1>Get direct taxi bookings: a 30-day plan for 1 to 20 vehicles</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Set up Google Business Profile and WhatsApp Business in week 1, collect reviews in week 2, test one small paid campaign in week 3, and write down what each channel gave you in week 4. Keep the channel that gives bookings at the lowest cost and drop the rest.</p></div>
<h2>Why direct bookings matter</h2>
<p>When a booking comes through a platform, the platform owns the customer relationship. When it comes through your own Maps listing, WhatsApp or booking link, you can build a direct relationship with the customer, as long as they share their contact details and agree to hear from you. Platforms still have a place, but build your own channels beside them. We do not state any platform's commission here because it changes; check the current terms of any platform you use.</p>
<h2>The 30-day plan</h2>
<h3>Week 1: be findable</h3>
<ul><li>Create or claim your <a href="/growth/google-business-profile-for-taxi-travel/">Google Business Profile</a> with correct categories, service area, hours and phone.</li>
<li>Set up <a href="/growth/whatsapp-business-for-taxi-travel/">WhatsApp Business</a> with a profile, catalog and quick replies.</li>
<li>Write your rate card once, in plain words (use the <a href="/tools/travel-quote-generator/">quote generator</a>).</li></ul>
<h3>Week 2: be trusted</h3>
<ul><li>After every drop, send the <a href="/growth/google-reviews-whatsapp-script/">review request</a> on WhatsApp.</li>
<li>Reply to every review, good or bad, in one or two honest lines.</li></ul>
<h3>Week 3: test one paid channel, small</h3>
<ul><li>Pick <a href="/growth/google-ads-for-taxi-travel/">Google search ads</a> for people who are searching now, or <a href="/growth/meta-ads-click-to-whatsapp-travel/">Meta ads to WhatsApp</a> for people who are browsing.</li>
<li>Decide your limit first with the <a href="/tools/ad-break-even-calculator/">break-even calculator</a>. Spend only an amount you can afford to lose while you learn.</li></ul>
<h3>Week 4: count and decide</h3>
<ul><li>For each channel write: enquiries, confirmed bookings, money earned, money spent.</li>
<li>Keep the one with the lowest cost per confirmed booking. Repeat it. Cut the weakest.</li></ul>
<h2>The part people skip: answer fast and keep records</h2>
<p>An enquiry that waits an hour often goes to the next operator. Quick replies and a ready rate card fix most of that. And once bookings grow, a notebook or WhatsApp group stops working: duty slips get lost, invoices go late, and khata balances drift. That is the point to move to software. See <a href="/guides/how-to-choose-taxi-travel-software/">how to choose taxi software</a>.</p>
{NOTE}'''

# ---------------------------------------------------------------- GBP
P2_F = [("Can I hide my home address on Google Business Profile?", "If you serve customers at their location and do not receive them at your address, Google lets you set up a service-area business and hide the address. Read Google's service-area guidance before you choose."),
        ("Can I put 'cab' and my city in the business name?", "Only if it is genuinely part of your real-world name. Google asks for the name as it appears on your signboard, stationery and vehicles. Adding keywords or locations that are not part of that name can get the profile suspended."),
        ("Why was my profile suspended?", "Common reasons in Google's rules are a name with extra keywords, an address that does not match, or failing verification. Google's notice does not always name the exact cause, so check your profile against its guidelines, correct it, and appeal through Google's process with clear evidence. Nobody outside Google can promise reinstatement.")]
P2 = f'''<h1>Google Business Profile for taxi and travel businesses</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Create a Google Business Profile using your real business name, pick the right category, mark your service area if you go to the customer, add your phone and hours, then verify it the way Google asks. Do not add keywords or a city to the name. Unapproved additions to the name can get a profile suspended.</p></div>
<h2>What to fill in, in order</h2>
<ol><li><b>Name:</b> exactly what is on your signboard, vehicles and bills. Not "Best Cheap Cab Jaipur 24x7" unless that is the real name.</li>
<li><b>Category:</b> choose the one that best describes the main thing you do, such as a taxi service or a travel agency, then add secondary categories that are true.</li>
<li><b>Address or service area:</b> if customers do not come to your office, set it as a service-area business and hide the street address as Google's guidance describes. Keep the service area to places you can really reach. Google explains the rules in its <a href="{GBP_SAB}" rel="noopener">service-area guidance</a>.</li>
<li><b>Phone:</b> a number that you answer. Missed calls from Maps are lost bookings.</li>
<li><b>Hours:</b> real hours. If you run 24 hours, say so only if someone really answers.</li>
<li><b>Photos:</b> your actual vehicles, your actual drivers in uniform if you have one, and your office if customers visit.</li>
<li><b>Services and description:</b> airport transfer, outstation, local rental, tour packages. Write what you really offer, in plain words.</li></ol>
<h2>Verification</h2>
<p>Google decides how you can verify, and it can include a video. Follow its current steps in the <a href="{GBP_VID}" rel="noopener">video verification help</a>. Have your vehicle and your signboard or business proof ready so you can show them clearly in one go.</p>
<h2>Mistakes that cause trouble</h2>
<ul><li>Keywords or the city added to the name.</li><li>Several profiles for the same business at the same place.</li><li>A fake address or a shared co-working address that is not yours.</li><li>Asking for reviews in return for money or discounts. Google does not allow reviews in exchange for incentives.</li></ul>
<h2>After it is live</h2>
<p>Reply to reviews, keep hours up to date, and ask every customer for a review with the <a href="/growth/google-reviews-whatsapp-script/">message in this guide</a>. We cannot promise where you will rank on Maps; Google decides that from relevance, distance and prominence.</p>
{src(("Google: service-area business", GBP_SAB), ("Google: video verification", GBP_VID), ("Google Business Profile Help", GBP_HELP))}
{NOTE}'''

# ---------------------------------------------------------------- reviews
P3_F = [("Is it allowed to ask customers for Google reviews?", "Yes, asking is fine. What Google does not allow is paying or rewarding people for reviews. So ask politely and offer nothing in return."),
        ("Should I only ask happy customers?", "Google asks businesses not to selectively request reviews only from happy customers. Send the request to everyone after a trip and take the good with the bad."),
        ("How do I get my review link?", "Open your Google Business Profile and use the option Google gives you to share a review link or QR code. The exact place in the menu changes, so check Google's current help page.")]
P3 = f'''<h1>Get more Google reviews for your taxi business: WhatsApp script and QR card</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Send one short WhatsApp message with your review link within an hour after every trip. Ask everyone, not just happy customers, offer nothing in return, and reply to each review. A printed QR card in the car makes it easier for customers who are still seated.</p></div>
<h2>The message (copy and change)</h2>
<div class="tool"><div class="out">Namaste [Name] ji, aapki [route] ki trip mein saath dene ke liye dhanyavaad. Apna anubhav Google par share kar dijiye, 1 minute lagega: [your review link]. Koi kami rahi ho to seedha bhi bata dijiye, hum sudhar karenge. - [Your name], [Business name]</div></div>
<p>Plain English version: "Thank you for travelling with us. If you have a minute, please share your experience on Google here: [link]. If anything went wrong, tell us directly and we will fix it."</p>
<h2>When to send it</h2>
<ul><li>Within an hour of the drop, while the trip is fresh.</li><li>After the final payment, so the review is not mixed up with a billing issue.</li><li>Once per trip. Do not send repeat reminders.</li><li>Send it only to customers who have agreed to receive messages from you. Tell them who you are and let them say stop.</li></ul>
<h2>The QR card</h2>
<p>Print a small card for the back seat: your business name, a line like "Tell Google about your ride", and the QR code of your review link. Use the QR code or link that Google gives you in your profile rather than a third-party generator that can expire. Keep it clean and honest. No offers, no discounts.</p>
<h2>Replying to reviews</h2>
<ul><li><b>Good review:</b> thank them in one or two lines. Mention only what the reviewer already wrote publicly; never share routes, dates, phone numbers or booking details.</li><li><b>Bad review:</b> say sorry for the specific problem, say what you will do, and offer a phone number. Do not argue in public.</li></ul>
<h2>What not to do</h2>
<ul><li>Do not pay for reviews or give discounts for them.</li><li>Do not write reviews yourself or ask staff to.</li><li>Do not filter out unhappy customers before asking.</li><li>Message only customers who have dealt with you directly. For passengers booked through an agent or aggregator, check that you are allowed to contact them.</li><li>When you reply in public, never share a customer's phone number or trip details.</li></ul>
{src(("Google Business Profile Help", GBP_HELP))}
{NOTE}'''

# ---------------------------------------------------------------- WhatsApp Business
P4_F = [("Is WhatsApp Business free?", "The WhatsApp Business app is free to download and use. Rules and any paid features can change, so check the current details on WhatsApp's own Business page."),
        ("Can I send a message to all my customers at once?", "In the Business app you can send broadcasts, but the recipient must have your number saved, and list-size and sending limits apply, so read WhatsApp's current rules. Send only to people who have agreed to hear from you and let them opt out. Do not use unofficial bulk-sender apps; they can get your number banned."),
        ("Can I keep my personal and business WhatsApp separate?", "Yes. The Business app is a separate app with its own business profile, and you can use it on a number different from your personal one.")]
P4 = f'''<h1>WhatsApp Business for taxi and travel: catalog, labels and quick replies</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Use the WhatsApp Business app on a number you answer, fill in the business profile, add your services to the catalog, set a greeting and away message, save your common answers as quick replies, and tag every chat with a label such as New, Quoted, Confirmed or Done. That alone stops most lost enquiries.</p></div>
<h2>Set-up checklist</h2>
<ol><li><b>Business profile:</b> name, category, address or area, hours, website or booking link.</li>
<li><b>Catalog:</b> one item each for airport transfer, local 8 hr / 80 km, outstation per km, and tour package. Describe what is included in plain words. Put a price only if it does not change often; otherwise write "quote on request".</li>
<li><b>Greeting message:</b> "Namaste! Please send pickup, drop, date, time and number of passengers. We reply within 10 minutes."</li>
<li><b>Away message:</b> for when you are driving or sleeping, with the time you will reply.</li>
<li><b>Quick replies:</b> type a short code like /quote and the full message appears. Save your rate card text, payment details, and "what is included".</li>
<li><b>Labels:</b> New enquiry, Quote sent, Confirmed, Trip done, Payment pending.</li></ol>
<h2>A booking enquiry flow that works</h2>
<ol><li>Customer messages. Your greeting asks for pickup, drop, date, time, passengers.</li>
<li>You send a clear quote from the <a href="/tools/travel-quote-generator/">quote generator</a>, with what is and is not included.</li>
<li>Label the chat Quote sent. If there is no reply in a day, send one polite follow-up.</li>
<li>When confirmed, label it Confirmed, send driver and car details a few hours before pickup.</li>
<li>After the trip, send the <a href="/growth/google-reviews-whatsapp-script/">review request</a>.</li></ol>
<h2>Broadcasts and repeat customers</h2>
<p>For festivals and long weekends you can send a broadcast to customers who have saved your number and agreed to receive it. Keep it short, useful and rare. Do not buy lists or message strangers.</p>
<h2>When WhatsApp alone stops working</h2>
<p>Once you have many enquiries and several cars, chats become your database and things slip: who has which car, which duty slip is pending, which agent owes money. That is when a booking system pays off. SafarSync is building a WhatsApp quote flow; today it handles the booking, duty slip, invoice and khata side.</p>
{src(("WhatsApp Business app", WA_BIZ), ("WhatsApp Help Center", WA_FAQ))}
{NOTE}'''

# ---------------------------------------------------------------- Google Ads
P5_F = [("How much should I spend on Google Ads for taxi bookings?", "Only an amount you can afford to lose while you learn. Work out the most one enquiry can cost before you lose money with the break-even calculator, then start small and watch real results."),
        ("What are negative keywords?", "They are words that stop your ad from showing. A taxi operator can block words such as 'driver job', 'driver vacancy', 'free', 'train' or 'bus' if those are not customers for you. Review the search terms report weekly and add what you find."),
        ("Should I choose Presence or Presence or interest?", "Google's setting 'Presence' shows ads to people who are in or regularly in your location. 'Presence or interest' can also reach people who show interest in the location. A local taxi service usually wants the stricter one. Check Google's explanation before you decide.")]
P5 = f'''<h1>Google Ads for taxi and travel businesses: search ads, call assets, negative keywords</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>Run Google search ads for people who are looking for a cab right now, with your phone number added as a call asset. Keep campaigns small and separate by service (airport, outstation, local rental), target the area you really serve, add negative keywords from day one, send calls to a phone that is answered, and judge results by cost per confirmed booking, not by clicks.</p></div>
<h2>Why search ads fit taxi work</h2>
<p>Someone typing "outstation cab" or "airport taxi" wants a cab soon. Search ads reach that person at that moment. The price per click depends on an auction, so we will not quote costs. Your own numbers will tell you.</p>
<h2>Set-up that avoids waste</h2>
<ol><li><b>One service per ad group:</b> airport, outstation, local rental, tour packages. Each gets its own ads and its own page or phone number.</li>
<li><b>Location:</b> pick only the cities or areas you serve, and read Google's <a href="{ADS_GEO}" rel="noopener">location targeting help</a> to choose between Presence and Presence or interest.</li>
<li><b>Call assets:</b> add your phone number so people can call straight from a responsive search ad. Google has retired the old stand-alone call ads: creating new ones ended in February 2026 and existing ones stop in February 2027, so use responsive search ads with call assets, as in Google's <a href="https://support.google.com/google-ads/answer/16619010" rel="noopener">transition guide</a>. Make sure the number is answered during the hours the ad runs.</li>
<li><b>Landing page:</b> ads send people to a page, so have a simple one with your service, area and phone number before you spend. If you have no website yet, start with Google Business Profile and WhatsApp.</li>
<li><b>Ad text:</b> say what you do, where, and what is included. Be specific: "Airport pickup, fixed fare, driver details on WhatsApp" is better than "Best taxi".</li>
<li><b>Negative keywords:</b> they have match types, so read Google's help on them. After you see real search terms, add the singular, plural, spelling and Hindi or Hinglish variants too. Start with: driver job, driver vacancy, free, train, bus, flight ticket, own car rental, and any aggregator names you do not want to attract.</li>
<li><b>Schedule:</b> show ads only in hours someone answers.</li></ol>
<h2>Measure the right thing</h2>
<ul><li>Clicks and calls are not bookings. Write down, for each call, whether it became a confirmed trip.</li>
<li>Divide money spent by confirmed bookings. That is your real cost per booking.</li>
<li>Use the <a href="/tools/ad-break-even-calculator/">break-even calculator</a> to see if that cost leaves you a profit.</li></ul>
<h2>Check weekly</h2>
<p>Open the search terms report and add the useless searches as negative keywords. Pause ad groups that spend and never book. Move the budget to the one that books.</p>
{src(("Google Ads: location targeting", ADS_GEO), ("Google Ads: transition from call ads to call assets", "https://support.google.com/google-ads/answer/16619010"), ("Google Ads Help", ADS_HELP))}
{NOTE}'''

# ---------------------------------------------------------------- Meta ads
P6_F = [("What is a click-to-WhatsApp ad?", "It is a Facebook or Instagram ad whose button opens a WhatsApp chat with your business, so the customer can ask for a quote immediately. Meta explains how to set it up in its Business Help Center."),
        ("Is Meta better than Google for taxi bookings?", "They do different jobs. Google reaches people who are searching now. Meta reaches people who are browsing, which suits tour packages and planned trips. Test one at a time with a small budget and compare cost per confirmed booking."),
        ("Will an ad make people book?", "No ad can promise that. It can start a conversation. Your reply speed, quote and trust decide whether it becomes a booking.")]
P6 = f'''<h1>Facebook and Instagram ads to WhatsApp for taxi and tour operators</h1>
<p class="byline">By {AU} · SafarSync · Updated 4 December 2026</p>
<div class="answer"><p>A click-to-WhatsApp ad shows on Facebook or Instagram and opens a chat with you when tapped. It suits tour packages, weekend trips and planned outstation travel. Start with one small test, one route or package, a clear first message, and a fast human reply.</p></div>
<h2>Where it fits</h2>
<p>People on Instagram are not searching for a cab; they are scrolling. So sell a trip, not a vehicle: "Jaipur to Udaipur weekend, 4 seater, driver included, quote in 10 minutes." Google search covers urgent need; Meta covers planned and inspired travel.</p>
<h2>What you need first</h2>
<p>Meta's set-up for these ads asks you to connect a Facebook Page and a WhatsApp Business account to your ad account, so use a business number, not your personal WhatsApp. Which connection route applies depends on how you create the ad. Follow the current steps in Meta's Business Help Center, because the menus and options change.</p>
<h2>A simple test</h2>
<ol><li><b>Pick one offer:</b> one route or one package. Not everything you sell.</li>
<li><b>Show something real:</b> a photo or short video of your actual car, route or customers (with permission).</li>
<li><b>Say what is included:</b> vehicle type, driver, days. Leave out prices that you cannot hold.</li>
<li><b>Prepare the first WhatsApp message:</b> ask date, pickup, passengers. Use a <a href="/growth/whatsapp-business-for-taxi-travel/">quick reply</a>.</li>
<li><b>Reply in minutes:</b> a slow reply wastes the ad money.</li>
<li><b>Count results:</b> chats started, quotes sent, confirmed bookings, money spent.</li></ol>
<h2>What to keep in mind</h2>
<ul><li>Ad rules and options change; follow the current guidance in Meta's Business Help Center.</li>
<li>Use only photos and videos you have the right to use.</li>
<li>Do not promise prices, availability or outcomes you cannot deliver.</li>
<li>Judge it by cost per confirmed booking using the <a href="/tools/ad-break-even-calculator/">break-even calculator</a>.</li></ul>
{src(("Meta Business Help Center", META_HELP), ("WhatsApp Business app", WA_BIZ))}
{NOTE}'''

PAGES = [HUB,
         art("/growth/get-direct-taxi-bookings/", "Get Direct Taxi Bookings: 30-Day Plan for Small Fleets | SafarSync",
             "A 30-day plan for 1 to 20 vehicle taxi and tour operators: Google Maps, WhatsApp, reviews, one small paid test, then count what worked.", "Get direct taxi bookings: a 30-day plan", P1, P1_F),
         art("/growth/google-business-profile-for-taxi-travel/", "Google Business Profile for Taxi and Travel Businesses | SafarSync",
             "How a taxi or travel operator sets up Google Business Profile: name, category, service area, verification and the mistakes that get profiles suspended.", "Google Business Profile for taxi and travel businesses", P2, P2_F),
         art("/growth/google-reviews-whatsapp-script/", "Get Google Reviews for Your Taxi Business: WhatsApp Script | SafarSync",
             "A Hinglish and English WhatsApp message to ask for Google reviews after a trip, when to send it, how to reply, and what Google does not allow.", "Get more Google reviews for your taxi business", P3, P3_F),
         art("/growth/whatsapp-business-for-taxi-travel/", "WhatsApp Business for Taxi and Travel | SafarSync",
             "Set up WhatsApp Business for a taxi or tour operator: profile, catalog, greeting, quick replies, labels and an enquiry-to-booking flow.", "WhatsApp Business for taxi and travel", P4, P4_F),
         art("/growth/google-ads-for-taxi-travel/", "Google Ads for Taxi and Travel Businesses in India | SafarSync",
             "How a small taxi or travel operator can run Google search and call ads without wasting money: location settings, negative keywords and what to measure.", "Google Ads for taxi and travel businesses", P5, P5_F),
         art("/growth/meta-ads-click-to-whatsapp-travel/", "Facebook and Instagram Ads to WhatsApp for Travel | SafarSync",
             "How click-to-WhatsApp ads on Facebook and Instagram can bring tour and outstation enquiries, and a simple small test to run first.", "Facebook and Instagram ads to WhatsApp for travel", P6, P6_F)]
