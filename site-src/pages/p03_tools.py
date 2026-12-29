D = "https://safarsync.com"
QUOTE_JS = r"""
<script>
(function(){
 var $=function(i){return document.getElementById(i)};
 function inr(n){return '₹'+Number(n||0).toLocaleString('en-IN',{maximumFractionDigits:2})}
 function build(){
  $('copyStatus').textContent='';
  var invalid=document.querySelector('#qt input:invalid');
  ['copy','wa','pr'].forEach(function(id){$(id).disabled=!!invalid});
  if(invalid){
   $('out').textContent='Check the value for '+invalid.labels[0].textContent+'.';
   return;
  }
  var km=+$('km').value||0, rate=+$('rate').value||0, days=+$('days').value||1, minkm=+$('minkm').value||0;
  var billkm=Math.max(km,minkm*days), base=billkm*rate+(+$('fixed').value||0);
  var allow=(+$('allow').value||0)*days, night=(+$('night').value||0);
  var sub=base+allow+night, taxp=+$('tax').value||0, tax=sub*taxp/100, total=sub+tax;
  var L=[];
  L.push('Quote for '+($('cust').value||'[Customer]'));
  L.push('Trip: '+($('from').value||'[From]')+' to '+($('to').value||'[To]')+($('dates').value?', '+$('dates').value:''));
  L.push('Vehicle: '+($('veh').value||'[Vehicle]')+', '+days+' day'+(days>1?'s':''));
  if(minkm && rate) L.push('Minimum: '+minkm+' km/day × '+days+' day'+(days>1?'s':'')+'. Estimated trip: '+km+' km.');
  var fixed=+$('fixed').value;
  if(rate || !fixed) L.push('Basis: '+billkm+' km at '+inr(rate)+'/km');
  if(fixed) L.push('Fixed charge: '+inr(fixed));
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
 function track(action){
  if(typeof gtag==='function') gtag('event','tool_action',{tool:'travel_quote',action:action});
 }
 $('copy').onclick=async function(){
  try{
   await navigator.clipboard.writeText($('out').textContent);
   $('copyStatus').textContent='Quote copied.';
   track('copy');
  }catch(e){
   var r=document.createRange();r.selectNodeContents($('out'));
   var sel=window.getSelection();sel.removeAllRanges();sel.addRange(r);
   $('copyStatus').textContent='Quote selected. Use Copy on your device.';
  }
 };
 $('wa').onclick=function(){track('open_whatsapp');window.open('https://wa.me/?text='+encodeURIComponent($('out').textContent),'_blank','noopener')};
 $('pr').onclick=function(){track('open_print');window.print()};
 build();
})();
</script>"""
Q_BODY = """
<h1>Free taxi and tour quote generator</h1>
<p class="byline">SafarSync · Free tool · Calculate in your browser, then choose how to share</p>
<div class="answer"><p>Fill in the trip and the rate and this tool writes a clear quote you can copy, print or send on WhatsApp. It adds up km, allowances and tax for you. You choose every number, including the tax percentage.</p></div>
<div class="tool" id="qt">
<div class="row"><div><label for="cust">Customer name</label><input id="cust" placeholder="Meera Sharma"></div><div><label for="dates">Dates</label><input id="dates" placeholder="12 Jan to 14 Jan"></div></div>
<div class="row"><div><label for="from">From</label><input id="from" placeholder="Jaipur"></div><div><label for="to">To</label><input id="to" placeholder="Udaipur"></div></div>
<div class="row"><div><label for="veh">Vehicle</label><input id="veh" placeholder="Innova Crysta, 6 seats"></div><div><label for="days">Days</label><input id="days" required type="number" min="1" value="1"></div></div>
<div class="row"><div><label for="km">Total km</label><input id="km" type="number" min="0" step="0.01" value="0"></div><div><label for="rate">Rate per km (₹)</label><input id="rate" type="number" min="0" step="0.01" value="0"></div></div>
<div class="row"><div><label for="minkm">Minimum km per day</label><input id="minkm" type="number" min="0" step="0.01" value="0"></div><div><label for="fixed">Fixed charge (₹, optional)</label><input id="fixed" type="number" min="0" step="0.01" value="0"></div></div>
<div class="row"><div><label for="allow">Driver allowance per day (₹)</label><input id="allow" type="number" min="0" step="0.01" value="0"></div><div><label for="night">Night halt total (₹)</label><input id="night" type="number" min="0" step="0.01" value="0"></div></div>
<div class="row"><div><label for="tax">Tax percentage that applies to you (%)</label><input id="tax" type="number" min="0" step="0.01" value="0"></div><div><label for="extra">Extra km rate (₹/km, optional)</label><input id="extra" type="number" min="0" step="0.01" value="0"></div></div>
<div class="row"><div><label for="adv">Advance to confirm (₹, optional)</label><input id="adv" type="number" min="0" step="0.01" value="0"></div><div><label for="valid">Valid till</label><input id="valid" placeholder="10 Jan"></div></div>
<label for="excl">Not included</label><input id="excl" placeholder="toll, parking and state entry tax as per actuals">
<label for="who">Your name and company (optional)</label><input id="who" placeholder="Raju, Khem Ji Travels">
<div class="out" id="out" aria-live="polite"></div>
<div class="btns"><button id="copy">Copy quote</button><button id="wa" class="alt">Send on WhatsApp</button><button id="pr" class="alt">Print or save PDF</button></div>
<p role="status" id="copyStatus"></p>
</div>
<div class="callout"><p>Tax depends on how you are registered and the service you supply. Set the tax percentage from the current rule on the <a href="https://www.gst.gov.in/" rel="noopener">official GST portal</a> or from your accountant. Leave it at 0 to show no tax line.</p></div>
<h2>How to write a good quote</h2>
<p>Read the <a href="/guides/travel-quote-template/">travel quote template guide</a> for what every quote should say, and how to avoid price arguments about toll, parking and extra km.</p>
<div class="cta"><h2>Ready to book the trip?</h2><p>See how a travel agency records an advance, assigns a car and bills from the duty slip in SafarSync.</p><a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>
"""
D_SCRIPT = """
<script>
(function(){
 const slip=document.getElementById('ds'), start=slip.querySelector('#opening'), end=slip.querySelector('#closing');
 function calculate(){
  const distance=slip.querySelector('output');
  const missing=!start.value || !end.value;
  const invalid=!start.validity.valid || !end.validity.valid ||
                (!missing && end.valueAsNumber<start.valueAsNumber);
  distance.textContent=invalid ? 'Check the readings. Closing km must be at least opening km.' :
    missing ? '________ km' : ((end.valueAsNumber-start.valueAsNumber).toLocaleString('en-IN',{maximumFractionDigits:2})+' km');
  slip.querySelector('button').disabled=invalid;
 }
 slip.addEventListener('input',calculate);
 slip.querySelector('button').addEventListener('click',function(){
  if(typeof gtag==='function') gtag('event','tool_action',{tool:'duty_slip',action:'open_print'});
  window.print();
 });
 window.addEventListener('beforeprint',function(){
  slip.querySelectorAll('input').forEach(function(input){input.nextElementSibling.textContent=input.value});
 });
 calculate();
})();
</script>"""

SLIP_FIELDS = [
    ('slip-no', 'Duty slip no.'), ('trip-date', 'Date'),
    ('passenger', 'Passenger / company'), ('contact', 'Phone'),
    ('vehicle', 'Vehicle type and number'), ('driver', 'Driver name'),
    ('package', 'Duty type / package'), ('route', 'Pickup and drop'),
    ('start', 'Start time'), ('end', 'End time'),
    ('opening', 'Opening km'), ('closing', 'Closing km'),
    ('expenses', 'Toll / parking / other'), ('allowance', 'Night halt / driver allowance'),
    ('passenger-sign', 'Passenger signature'), ('driver-sign', 'Driver signature'),
]


def slip_field(key, label):
    attrs = 'type="number" min="0" step="0.01" inputmode="decimal"' if key in ('opening', 'closing') else ''
    return f'<div><label for="{key}">{label}</label><input id="{key}" {attrs}><span class="paper-value" aria-hidden="true"></span></div>'


D_BODY = """
<h1>Printable taxi duty slip</h1>
<p class="byline">Free trip sheet · No sign-up</p>
<div class="answer"><p>Print a blank slip or fill it here. Enter both odometer readings to calculate the distance. Choose Save as PDF in your print dialog for a digital copy. Ask the driver and passenger to sign the printed slip.</p></div>
<div class="tool" id="ds">
""" + "\n".join('<div class="row">' + ''.join(slip_field(*f) for f in SLIP_FIELDS[i:i+2]) + '</div>'
                 for i in range(0, len(SLIP_FIELDS), 2)) + """
<p>Distance travelled <output for="opening closing" aria-live="polite">________ km</output></p>
<div class="btns"><button>Print or save PDF</button></div>
</div>
<p>Need an example? See a <a href="/guides/duty-slip-format/#example">filled local duty slip</a> and how to check the package limit before billing.</p>
<div class="cta"><h2>Capture the slip on the driver’s phone</h2><p>In SafarSync the driver can record odometer photos, expenses and the passenger’s signature on an assigned trip.</p><a class="btn btn-lg" href="/digital-duty-slip-software/">See digital duty slips</a></div>
"""
PAGES = [
 {"lastmod": "2026-12-29", "path": "/tools/travel-quote-generator/", "title": "Free Travel Quote Generator for Taxi and Tour Operators | SafarSync",
  "description": "Make a clear taxi or tour quote in seconds: km, allowances and tax added up for you. Copy it, print it or send on WhatsApp. Free, runs in your browser.",
  "crumbs": [("Home", "/"), ("Guides", "/guides/")], "crumb_name": "Travel quote generator", "body": Q_BODY, "script": QUOTE_JS, "priority": "0.8",
  "ld": [{"@type": "WebApplication", "@id": D + "/tools/travel-quote-generator/#app", "name": "Travel quote generator", "url": D + "/tools/travel-quote-generator/", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "publisher": {"@id": D + "/#organization"}}]},
 {"lastmod": "2026-12-29", "path": "/tools/duty-slip-template/", "title": "Free Taxi Duty Slip PDF Template | Fill and Print | SafarSync",
  "description": "Fill a taxi duty slip online, calculate distance from odometer readings and print or save as PDF. Leave it blank for a reusable driver trip sheet.",
  "crumbs": [("Home", "/"), ("Guides", "/guides/")], "crumb_name": "Duty slip template", "body": D_BODY, "script": D_SCRIPT, "priority": "0.7"},
]
