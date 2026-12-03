D = "https://safarsync.com"
QUOTE_JS = r"""
<script>
(function(){
 var $=function(i){return document.getElementById(i)};
 function inr(n){return '₹'+Number(n||0).toLocaleString('en-IN',{maximumFractionDigits:2})}
 function build(){
  var km=+$('km').value||0, rate=+$('rate').value||0, days=+$('days').value||1, minkm=+$('minkm').value||0;
  var billkm=Math.max(km,minkm*days), base=billkm*rate+(+$('fixed').value||0);
  var allow=(+$('allow').value||0)*days, night=(+$('night').value||0);
  var sub=base+allow+night, taxp=+$('tax').value||0, tax=sub*taxp/100, total=sub+tax;
  var L=[];
  L.push('Quote for '+($('cust').value||'[Customer]'));
  L.push('Trip: '+($('from').value||'[From]')+' to '+($('to').value||'[To]')+($('dates').value?', '+$('dates').value:''));
  L.push('Vehicle: '+($('veh').value||'[Vehicle]')+', '+days+' day'+(days>1?'s':''));
  L.push('Basis: '+billkm+' km at '+inr(rate)+'/km'+(+$('fixed').value?' + fixed '+inr($('fixed').value):''));
  if(allow) L.push('Driver allowance: '+inr(allow));
  if(night) L.push('Night halt: '+inr(night));
  if(taxp) L.push('Tax ('+taxp+'%): '+inr(tax));
  L.push('Total: '+inr(total));
  L.push('Not included: '+($('excl').value||'toll, parking and state entry tax as per actuals'));
  if(+$('extra').value) L.push('Extra km: '+inr($('extra').value)+'/km');
  if(+$('adv').value) L.push('To confirm: advance '+inr($('adv').value));
  if($('valid').value) L.push('Valid till: '+$('valid').value);
  if($('who').value) L.push('— '+$('who').value);
  $('out').textContent=L.join('\n');
 }
 document.querySelectorAll('#qt input,#qt textarea').forEach(function(e){e.addEventListener('input',build)});
 $('copy').onclick=function(){navigator.clipboard.writeText($('out').textContent);this.textContent='Copied'; var b=this; setTimeout(function(){b.textContent='Copy quote'},1500)};
 $('wa').onclick=function(){window.open('https://wa.me/?text='+encodeURIComponent($('out').textContent),'_blank','noopener')};
 $('pr').onclick=function(){window.print()};
 build();
})();
</script>"""
Q_BODY = """
<h1>Free travel quote generator</h1>
<p class="byline">SafarSync · Free tool · Runs in your browser, nothing is saved or sent</p>
<div class="answer"><p>Fill in the trip and the rate and this tool writes a clear quote you can copy, print or send on WhatsApp. It adds up km, allowances and tax for you. You choose every number, including the tax percentage.</p></div>
<div class="tool" id="qt">
<div class="row"><div><label for="cust">Customer name</label><input id="cust" placeholder="Meera Sharma"></div><div><label for="dates">Dates</label><input id="dates" placeholder="12 Jan to 14 Jan"></div></div>
<div class="row"><div><label for="from">From</label><input id="from" placeholder="Jaipur"></div><div><label for="to">To</label><input id="to" placeholder="Udaipur"></div></div>
<div class="row"><div><label for="veh">Vehicle</label><input id="veh" placeholder="Innova Crysta, 6 seats"></div><div><label for="days">Days</label><input id="days" type="number" min="1" value="1"></div></div>
<div class="row"><div><label for="km">Total km</label><input id="km" type="number" min="0" value="0"></div><div><label for="rate">Rate per km (₹)</label><input id="rate" type="number" min="0" value="0"></div></div>
<div class="row"><div><label for="minkm">Minimum km per day</label><input id="minkm" type="number" min="0" value="0"></div><div><label for="fixed">Fixed charge (₹, optional)</label><input id="fixed" type="number" min="0" value="0"></div></div>
<div class="row"><div><label for="allow">Driver allowance per day (₹)</label><input id="allow" type="number" min="0" value="0"></div><div><label for="night">Night halt total (₹)</label><input id="night" type="number" min="0" value="0"></div></div>
<div class="row"><div><label for="tax">Tax percentage that applies to you (%)</label><input id="tax" type="number" min="0" step="0.5" value="0"></div><div><label for="extra">Extra km rate (₹/km, optional)</label><input id="extra" type="number" min="0" value="0"></div></div>
<div class="row"><div><label for="adv">Advance to confirm (₹, optional)</label><input id="adv" type="number" min="0" value="0"></div><div><label for="valid">Valid till</label><input id="valid" placeholder="10 Jan"></div></div>
<label for="excl">Not included</label><input id="excl" placeholder="toll, parking and state entry tax as per actuals">
<label for="who">Your name and company (optional)</label><input id="who" placeholder="Raju, Khem Ji Travels">
<div class="out" id="out" aria-live="polite"></div>
<div class="btns"><button id="copy">Copy quote</button><button id="wa" class="alt">Send on WhatsApp</button><button id="pr" class="alt">Print</button></div>
</div>
<div class="callout"><p>Tax depends on how you are registered and the service you supply. Set the tax percentage from the current rule on the <a href="https://www.gst.gov.in/" rel="noopener">official GST portal</a> or from your accountant. Leave it at 0 to show no tax line.</p></div>
<h2>How to write a good quote</h2>
<p>Read the <a href="/guides/travel-quote-template/">travel quote template guide</a> for what every quote should say, and how to avoid price arguments about toll, parking and extra km.</p>
<div class="cta"><h2>Turn quotes into bookings in one tap</h2><p>In SafarSync a quote becomes a booking, a duty slip and a receipt, and the invoice follows from the trip.</p><a class="btn btn-lg" href="https://travel-manager.sfxsupport.com/welcome#demo" rel="noopener">Book a free demo</a></div>
"""
D_BODY = """
<h1>Printable duty slip</h1>
<p class="byline">SafarSync · Free template · Fill on screen or print blank</p>
<div class="answer"><p>This is a one-page duty slip with the fields a taxi or travel office needs to bill a duty: passenger, vehicle, driver, times, opening and closing km, extras and both signatures. Fill the top on screen if you like, then print.</p></div>
<div class="tool" id="ds">
<div class="row"><div><label>Duty slip no.</label><input></div><div><label>Date</label><input type="date"></div></div>
<div class="row"><div><label>Passenger / company</label><input></div><div><label>Phone</label><input></div></div>
<div class="row"><div><label>Vehicle type and number</label><input></div><div><label>Driver name</label><input></div></div>
<div class="row"><div><label>Duty type / package</label><input placeholder="Local 8 hr 80 km / Airport / Outstation"></div><div><label>Pickup and drop</label><input></div></div>
<div class="row"><div><label>Start time</label><input></div><div><label>End time</label><input></div></div>
<div class="row"><div><label>Opening km</label><input></div><div><label>Closing km</label><input></div></div>
<div class="row"><div><label>Toll / parking / other</label><input></div><div><label>Night halt / driver allowance</label><input></div></div>
<div class="row"><div><label>Passenger signature</label><input style="height:3.2rem"></div><div><label>Driver signature</label><input style="height:3.2rem"></div></div>
<div class="btns"><button onclick="window.print()">Print this slip</button></div>
</div>
<h2>How to fill it</h2>
<p>The step-by-step is in the <a href="/guides/duty-slip-format/">duty slip format guide</a>: what each field is for and which mistakes cause billing disputes.</p>
<div class="cta"><h2>Stop chasing paper slips</h2><p>SafarSync's driver app captures km, toll, photos and the passenger's signature on the phone.</p><a class="btn btn-lg" href="/features/#duty">See duty slips</a></div>
"""
PAGES = [
 {"path": "/tools/travel-quote-generator/", "title": "Free Travel Quote Generator for Taxi and Tour Operators | SafarSync",
  "description": "Make a clear taxi or tour quote in seconds: km, allowances and tax added up for you. Copy it, print it or send on WhatsApp. Free, runs in your browser.",
  "crumbs": [("Home", "/"), ("Guides", "/guides/")], "crumb_name": "Travel quote generator", "body": Q_BODY, "script": QUOTE_JS, "priority": "0.8",
  "ld": [{"@type": "WebApplication", "@id": D + "/tools/travel-quote-generator/#app", "name": "Travel quote generator", "url": D + "/tools/travel-quote-generator/", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "publisher": {"@id": D + "/#organization"}}]},
 {"path": "/tools/duty-slip-template/", "title": "Printable Duty Slip Template for Taxi and Travel Offices | SafarSync",
  "description": "A free one-page duty slip you can fill on screen and print: passenger, vehicle, driver, times, opening and closing km, extras and signatures.",
  "crumbs": [("Home", "/"), ("Guides", "/guides/")], "crumb_name": "Duty slip template", "body": D_BODY, "priority": "0.7"},
]
