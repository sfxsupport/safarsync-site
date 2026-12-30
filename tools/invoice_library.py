"""Content and static rendering for SafarSync Invoice's public resource library."""
from html import escape as h
import re

ROOT = '/invoice/'
# Each form supplies a different worked example. Amount fields are in INR.
SAMPLES = {
    'taxi-invoice': ('Taxi invoice', 'Show the fare, driver allowance and tolls for an outstation taxi ride.',
        'Jaipur to Jodhpur', 'RJ demo cab · 2 days',
        [('Vehicle hire', 8600), ('Driver allowance', 800), ('Tolls & parking', 540)], 2500,
        'For a multi-day ride, confirm the daily minimum and driver allowance before quoting. Keep toll receipts with the booking and include only the expenses agreed with the customer.', 'outstation-fare'),
    'airport-transfer': ('Airport transfer bill', 'Separate pickup, waiting time and terminal parking for a flight transfer.',
        'Terminal 2 to Colaba', 'Arrival pickup · Flight XX 123',
        [('Airport pickup', 1450), ('Extra waiting', 250), ('Terminal parking', 180)], 0,
        'Note the pickup terminal and agreed waiting allowance. If the fare already covers parking, set the separate parking line to zero. Confirm the pickup time when a flight is delayed.', 'local-package'),
    'tour-package': ('Tour package invoice', 'Break a family holiday into accommodation, local transport and sightseeing costs.',
        'Udaipur lake tour', '2 nights · 4 guests',
        [('Hotel stay', 12800), ('Local transport', 5600), ('Sightseeing', 2400)], 7500,
        'List how many guests and nights the package covers. If a guest pays for tickets directly, leave those tickets out of your total. Record the booking deposit once.', 'split-fare'),
    'corporate-travel': ('Corporate travel bill', 'Match multiple staff trips to one reference and show reimbursable costs.',
        'December staff transfers', 'PO-204 · Cost centre North',
        [('Office transfers', 24000), ('Late pickups', 3600), ('Approved extras', 820)], 0,
        'Use the billing contact and purchase order from the company. Match each pickup to the trip log, check late pickups separately and keep the backup documents ready for accounts.', 'payment-reminder'),
    'local-rental': ('Local rental invoice', 'Show the base package, extra distance and overtime as separate lines on a city hire bill.',
        'City hire · Jaipur', '8 hours · 80 km included',
        [('Rental package', 2200), ('Extra kilometres', 300), ('Overtime', 200)], 500,
        'Keep pickup and drop times with the opening and closing odometer readings. Apply the extra kilometre rate only to distance above the agreed package limit.', 'local-package'),
    'advance-receipt': ('Advance receipt', 'Acknowledge a booking deposit and show how much you still need to collect from the customer.',
        'Manali weekend booking', 'Booking BK-110 · UPI',
        [('Agreed trip amount', 18000)], 5000,
        'Check the credit before acknowledging a deposit. Keep the booking reference on the receipt so the same payment can be applied when the final bill is issued.', 'balance-due'),
}
# Fields use (name, label, initial value, unit kind). Money is calculated in paise.
TOOLS = {
    'outstation-fare': ('Outstation fare calculator','Compare a daily kilometre minimum with actual distance and include driver charges.',
        [('distance','Distance (km)',420,'count'),('days','Trip days',2,'positive'),('minimum','Minimum km / day',250,'count'),('rate','Rate / km (₹)',15,'money'),('driver','Driver / day (₹)',400,'money'),('extras','Tolls & parking (₹)',500,'money')],
        'The higher of actual kilometres and the agreed daily minimum times the trip days is billed. At 420 km over two days with a 250 km minimum per day, you charge for 500 km. Add the driver allowance for each day and tolls once.', 'taxi-invoice'),
    'local-package': ('Local package calculator','Work out the cost of a local rental when the trip goes over time or distance.',
        [('base','Base package (₹)',2200,'money'),('hours','Hours included',8,'count'),('km','Included km',80,'count'),('used','Hours used',9,'count'),('actual','Actual km',100,'count'),('hourly','Extra hour (₹)',200,'money'),('rate','Extra km (₹)',15,'money')],
        'The base price covers the included hours and kilometres. For a 9-hour, 100 km ride on an 8-hour, 80 km package, add one extra hour and 20 extra kilometres. Use whole hours based on your agreed billing terms.', 'local-rental'),
    'split-fare': ('Group fare splitter','Divide the remaining trip cost equally and allocate spare paise exactly.',
        [('total','Shared trip cost (₹)',15750,'money'),('advance','Group deposit (₹)',3000,'money'),('people','Paying guests',4,'positive')],
        'First deduct any deposit that belongs to the whole group. Divide the remainder by the number of paying guests. If the total cannot be split evenly, the first guests pay one extra paisa each until the full amount is covered.', 'tour-package'),
    'balance-due': ('Balance due calculator','Check the amount still owed after an advance, later payments and a discount.',
        [('total','Trip amount (₹)',12500,'money'),('discount','Discount (₹)',500,'money'),('advance','Advance (₹)',4500,'money'),('received','Paid later (₹)',2500,'money')],
        'Subtract the discount from the trip amount. Add the advance and later payments, then compare that sum with the revised bill. If the customer overpaid, verify the credit before recording a refund or carrying it forward.', 'advance-receipt'),
    'payment-reminder': ('Payment reminder writer','Prepare a short message in English or Hindi and copy it to your WhatsApp chat.',
        [('customer','Customer','Meera','text'),('invoice','Invoice number','HC-1042','text'),('amount','Balance (₹)',4950,'money'),('language','Language','English','select')],
        'Check the latest payment record before sending a reminder. Copy the draft, confirm the recipient in WhatsApp and attach the invoice if needed. This tool never sends a message.', 'balance-due'),
}
GUIDES = {
    'getting-started': ('Start your free trial','Request access, complete manual approval and get your first agency workspace ready.',
        [('Request a trial','Use the trial button on this page. If WhatsApp opens, share your agency name and ask for the signup link. The request itself does not start the trial.'),
         ('Register your agency','Use the signup link to enter your agency name, contact name, work email and a new password. Keep the confirmation screen open or return later to sign in.'),
         ('Wait for approval','Your seven days start when the owner approves the workspace. If you already applied, use the same email to sign in instead of registering twice.')],
        'Keep your password private. A trial request never needs a UPI PIN or an OTP in chat.', 'first-invoice'),
    'first-invoice': ('Create your first invoice','Go from a fresh workspace to an issued invoice with a customer and itemised charges.',
        [('Choose New invoice','From Home, choose New invoice. Pick the document type and layout, then select an existing customer or add one.'),
         ('Build a draft','Choose Add trip for journey charges or Add line item for a separate service. Enter agreed charges and apply only the advances that belong to this booking. Save the draft.'),
         ('Check and issue','Open Live summary to check the balance and use Preview PDF to inspect the layout. Choose Review & issue when the customer, charges and totals are correct.')],
        'A draft can still change. Review an issued invoice before sharing the original PDF with your customer.', 'share-invoice'),
    'branding': ('Set up invoice branding','Add your agency identity and verify the printed details before sharing a PDF.',
        [('Start with company details','Sign in as the agency administrator. Open Setup and go to Company & branding. Check the business name, address and contact information.'),
         ('Choose the logo and layout','Upload a clear logo with space around the edges. Choose an invoice template and use the layout controls to select the fields that belong on the document.'),
         ('Review a sample','Preview a draft with a long customer name and several charges. Check the logo, page breaks and total on a phone before using the design for a real invoice.')],
        'Changing a layout will not rewrite previously issued original PDFs. Check a new draft to see your changes.', 'first-invoice'),
    'share-invoice': ('Share an invoice on WhatsApp','Send an issued PDF or a time-limited invoice link and manage access later.',
        [('Choose the right invoice','Open Invoices, select the issued document and confirm its number and customer. Use Download PDF if you want to send a file.'),
         ('Choose a delivery method','Attach the PDF in the customer’s chat, or open More and use Copy invoice link when sharing is enabled. Check the link expiry and recipient before you send.'),
         ('Manage a link','Return to the invoice to review shared links. Revoke the link if it reached the wrong person. Revoking it cannot recall a file someone already downloaded.')],
        'If sharing is missing, ask the agency administrator to check your role and whether sharing is enabled for the workspace.', 'payment-reminder'),
    'renewal': ('Renew by UPI','Submit a monthly renewal and see what to check while approval is pending.',
        [('Open Subscription','Sign in as the agency administrator and check your access deadline. If the receiver is unavailable, contact support before paying.'),
         ('Submit the bank reference','Check the receiver shown in the workspace. After paying ₹499, enter the 12-digit UPI reference and payment date. You may attach a cropped receipt.'),
         ('Check the result','A pending submission is awaiting a bank-credit check. If rejected, read the reason and correct the reference. Once approved, one calendar month is added to your remaining access or starts at approval if expired.')],
        'A pending reference does not require a second payment. Never send a UPI PIN or an OTP to support.', 'pricing'),
    'android': ('Install on Android','Keep the Invoice workspace on your home screen and check what to do if it will not open.',
        [('Open the workspace','After approval, open the agency sign-in link in Chrome on Android. Sign in and make sure your invoice dashboard loads.'),
         ('Add the app','Choose Install app in the workspace menu when available. You can also use Add to Home screen in the Chrome menu and follow the device prompt.'),
         ('Confirm access','Open SafarSync from the home screen. If the sign-in screen appears, use your agency account. A working internet connection is required to load and save invoices.')],
        'If you opened the link inside a messaging app, open it in Chrome first. If the app is already installed, check your launcher.', 'getting-started'),
}
GROUPS = {
    'templates':('Invoice templates','Choose a bill or receipt, edit the sample charges and print a copy to see how the finished document reads.',SAMPLES,'file'),
    'tools':('Free travel billing tools','Check a fare, split a group bill or draft a payment reminder. Try the tools without creating an account.',TOOLS,'calculator'),
    'help':('Invoice help centre','Follow step-by-step guides for your first invoice, agency branding, Android setup, sharing and renewals.',GUIDES,'guide'),
}
PRICE=('Pricing','Start with seven free days after approval. Pay ₹499 per agency each month by manual UPI to keep creating invoices.')
PAGES = {**{k:v[:2] for k,v in GROUPS.items()},'pricing':PRICE,**SAMPLES,**TOOLS,**GUIDES}


def link(slug):
    return ROOT+slug+'/'

def icon(name):
    return f'<svg aria-hidden="true"><use href="#{name}"/></svg>'

def group_for(slug):
    return next((k for k,v in GROUPS.items() if slug in v[2]), None)

def cards(slugs):
    parts=[]
    for slug in slugs:
        title,desc=PAGES[slug][:2]
        group=group_for(slug) or slug
        symbol=GROUPS[group][-1] if group in GROUPS else 'check'
        parts.append(f'<a class="entry {group}" href="{link(slug)}"><span>{icon(symbol)}</span><div><h3>{h(title)}</h3><p>{h(desc)}</p></div>{icon("arrow")}</a>')
    return '<div class="entries">'+''.join(parts)+'</div>'

def field(key,label,value,kind):
    if kind=='select':
        control=f'<select name="{key}"><option>English</option><option>हिन्दी</option></select>'
    elif kind=='text':
        control=f'<input name="{key}" value="{h(value)}" maxlength="60" required>'
    else:
        money=kind=='money'
        maximum=9999999 if money else 100000
        control=f'<input name="{key}" type="number" value="{value}" min="{int(kind=="positive")}" max="{maximum}" step="{"0.01" if money else "1"}" inputmode="{"decimal" if money else "numeric"}" required>'
    return '<label>'+h(label)+control+'</label>'

def interactive(slug):
    item=PAGES[slug]
    title=item[0]
    sample=slug in SAMPLES
    reminder=slug=='payment-reminder'
    if sample:
        route,reference,charges,advance=item[2:6]
        fields=[('agency','Agency','Hillside Cabs','text'),('customer','Customer','Sample Company' if slug=='corporate-travel' else 'Meera Sharma','text'),
                ('trip','Trip / route',route,'text'),('ref','Booking details',reference,'text')]
        fields.extend(('line'+str(i),label+' (₹)',price,'money') for i,(label,price) in enumerate(charges))
        fields.append(('advance','Advance (₹)',advance,'money'))
        inputs='Edit this sample'
        output=f'<small>Sample only</small><h2>{h(title)}</h2><div data-bill></div>'
    else:
        fields=item[2]
        inputs='Message details' if reminder else 'Your figures'
        output='<h2>'+('Your draft' if reminder else 'Breakdown')+'</h2>'
    fields=''.join(field(*values) for values in fields)
    button=('<button type="button" class="primary" data-copy>'+icon('file')+'Copy message</button>' if reminder else
        '<button type="button" class="primary" data-print>'+icon('download')+'Print / Save PDF</button>')
    return f"""<section class="workbench" data-kind="{slug}">
    <form class="sheet" autocomplete="off"><div class="sheet-top"><h2>{inputs}</h2><button type="reset">Reset</button></div>
    <div class="fields">{fields}</div><p class="hint">This example stays in your browser. Refresh to clear changes.</p></form>
    <div class="sheet output">{output}<div data-result aria-live="polite"></div>
    <p class="hint">{"Illustrative sample only. No invoice or receipt has been issued." if sample else "Check the figures against your agreed rates." if not reminder else "Check the recipient before sending."}</p>
    {button}<span role="status" data-feedback></span></div>
    </section>"""

def guide(slug):
    steps=GUIDES[slug][2]
    return '<ol class="how">'+''.join(f'<li><h2>{h(title)}</h2><p>{h(text)}</p></li>' for title,text in steps)+'</ol>'

def pricing():
    return """<section class="cost"><div class="sheet">
    <h2>SafarSync Invoice</h2><p><b>₹499</b> per month, per agency</p>
    <ul><li>Seven free days from approval</li><li>Branded invoices and PDF downloads</li>
    <li>Advance and balance tracking</li><li>Manual UPI renewal with payment history</li></ul>
    <a class="primary" data-trial href="{{trial}}">{{trial_label}}<svg><use href="#arrow"/></svg></a></div>
    <div><h2>What happens after I apply?</h2>
    <p>We review the registration before your trial starts. No card is required. You decide when to renew.</p>
    <h2>Do I lose days if I pay early?</h2><p>Unused days carry forward. For example, if your access ends on 10 May and a payment is approved on 8 May, your new end date is 10 June.</p>
    <h2>What if my plan expires?</h2><p>Existing invoices stay available to view. Users with download access can still save PDFs. Renew to resume creating and editing.</p>
    <a href="/invoice/renewal/">See the UPI renewal steps →</a></div></section>"""

def render_page(template,slug):
    title,desc=PAGES[slug][:2]
    group=group_for(slug)
    parent=GROUPS[group][0] if group else ''
    crumb=f'<a href="{ROOT}">Invoice</a>'+(f' / <a href="{link(group)}">{parent}</a>' if group else '')
    intro=f'<div class="library-head"><div class="wrap"><div class="trail">{crumb}</div><h1>{h(title)}</h1><p>{h(desc)}</p></div></div>'
    if slug in GROUPS:
        body=cards(GROUPS[slug][2])
    elif slug=='pricing':
        body=pricing()
    else:
        body=guide(slug) if slug in GUIDES else interactive(slug)
        note,next_page=PAGES[slug][-2:]
        body+=f'<aside class="notes"><div><h2>{"Good to know" if slug in GUIDES else "How to use this example"}</h2><p>{h(note)}</p></div>'+cards([next_page])+'</aside>'
    if slug!='pricing':
        body+='''<div class="offer"><div><h2>SafarSync Invoice</h2><p>7 days free after approval, then ₹499/month.</p></div><a href="{{trial}}" data-trial class="primary">{{trial_label}}<svg><use href="#arrow"/></svg></a></div>'''
    head=template[:template.index('<main id="main">')]
    head=re.sub(r'<title>.*?</title>',f'<title>{h(title)} | SafarSync Invoice</title>',head)
    head=re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*"',lambda m:m[1]+h(desc)+'"',head)
    head=re.sub(r'(<meta property="og:title" content=")[^"]*"',lambda m:m[1]+h(title)+' | SafarSync Invoice"',head)
    head=head.replace('https://safarsync.com/invoice/"','https://safarsync.com'+link(slug)+'"')
    head=head.replace('href="'+link(group or slug)+'"', 'aria-current="page" href="'+link(group or slug)+'"')
    footer=template[template.index('<footer>'):template.index('</footer>')+9]
    return head+'<main class="library" id="main">'+intro+'<div class="wrap lib-content">'+body+'</div></main>'+footer+'</body></html>\n'
