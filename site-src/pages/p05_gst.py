import importlib.util, os
spec = importlib.util.spec_from_file_location("p02", os.path.join(os.path.dirname(__file__), "p02_guides.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
F = [("Does a taxi operator have to charge GST?", "It depends on your registration status, your turnover and the type of service. Check the registration rules on the official GST portal and ask your chartered accountant, because exemptions and thresholds depend on your state and supplies."),
     ("Is a duty slip a GST invoice?", "A duty slip records the trip. A tax invoice has its own mandatory fields under the GST invoice rules. Do not treat a duty slip as a tax invoice unless the rules say it qualifies for your case; confirm with your accountant."),
     ("Which GST rate should I put on a taxi invoice?", "The rate depends on the exact service and its conditions, such as whether fuel is included and which input tax credit conditions apply. Read the current CBIC services rate table and confirm with your accountant. This guide does not state a rate on purpose.")]
body = """<h1>GST invoice for taxi and travel operators: what to check</h1>
<p class="byline">By Abhay Nama · SafarSync · Sources checked 4 December 2026 · This is general information, not tax advice</p>
<div class="answer"><p>The GST rate and rules for a taxi or tour invoice depend on the exact service, whether fuel is included, your registration and the conditions attached to the rate. This guide lists what to check and the official place to check it. Confirm the final treatment with your chartered accountant.</p></div>

<h2 id="why-no-rate">Why does this guide not give one rate?</h2>
<p>Passenger transport, renting a vehicle with an operator and tour operator services sit under different headings in the CBIC services rate table, and each has its own conditions, for example about fuel being included and about input tax credit. The table also changes. A single number on a web page would be wrong for some operators and out of date for others, so check the <a href="https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html" rel="noopener">CBIC GST rates for services</a> yourself and note the date.</p>

<h2 id="classify">How do you decide which service you supply?</h2>
<ol>
<li><strong>Passenger transport:</strong> you carry passengers from one place to another.</li>
<li><strong>Renting a vehicle with an operator:</strong> the customer has the vehicle at their disposal for a period.</li>
<li><strong>Tour operator service:</strong> you plan and arrange a tour, usually with accommodation and transport in one price.</li>
</ol>
<p>The same business can supply more than one of these. Look at each invoice, not at the business name.</p>

<h2 id="fields">What must a tax invoice contain?</h2>
<p>The mandatory fields are set out in the GST invoice rules: supplier and recipient details, a serial number, the date, a description and SAC code, the value, the tax split, place of supply and a reverse-charge statement where it applies. Read the current text on the <a href="https://cbic-gst.gov.in/gst-invoice-rules.html" rel="noopener">CBIC invoice rules page</a> rather than a summary from a blog, including ours.</p>

<h2 id="split">When is it CGST and SGST, and when IGST?</h2>
<p>It depends on the place of supply and the location of the supplier. Your invoice software should print CGST and SGST for supplies inside your state and IGST otherwise, with the customer's GSTIN when they are registered. SafarSync prints CGST and SGST or IGST on the invoice from the rates and details you set. Confirm the place-of-supply treatment for your trips with your accountant.</p>

<h2 id="registration">Do you need to register?</h2>
<p>Registration depends on your turnover, your state and the services you supply. Start from the <a href="https://www.gst.gov.in/" rel="noopener">official GST portal</a>.</p>

<h2 id="einvoice">Do you need e-invoicing?</h2>
<p>E-invoicing applies above a turnover threshold that has changed over time and has exclusions. The Invoice Registration Portal publishes the current timeline at <a href="https://einvoice6.gst.gov.in/content/einvoice-mandate/" rel="noopener">its e-invoice mandate page</a>. Check it for your turnover.</p>

<h2 id="checklist">A checklist before you issue the invoice</h2>
<ul>
<li>Which service is this: passenger transport, vehicle rental with operator, or tour operator?</li>
<li>Does the rate you use match the CBIC table row and its conditions today?</li>
<li>Does the invoice carry every mandatory field?</li>
<li>Is the advance taken off and the receipt recorded?</li>
<li>Does the customer's GSTIN match the details on the booking?</li>
</ul>

<h2 id="safarsync">How does SafarSync help?</h2>
<p>SafarSync makes the invoice from the trip, with the advance taken off, and prints CGST and SGST or IGST with the customer's GSTIN. It also gives GST summary and GST invoice reports for GSTR-1 and GSTR-3B. It applies the rate you set; it does not decide the rate for you. See <a href="/gst-invoicing-taxi-travel/">GST invoicing in SafarSync</a>.</p>
""" + m.faq_html(F) + m.CTA
PAGES = [m.art("/guides/gst-invoice-for-taxi-and-travel/", "GST Invoice for Taxi and Travel Operators: What to Check | SafarSync",
  "What a taxi or travel operator should check before issuing a GST invoice: service type, rate conditions, mandatory fields, CGST/SGST vs IGST, and official sources.",
  "GST invoice for taxi and travel operators: what to check", body, F)]
