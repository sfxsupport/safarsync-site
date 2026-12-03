D = "https://safarsync.com"
BODY = """<h1>Ad break-even calculator for taxi and travel operators</h1>
<p class="byline">SafarSync · Free tool · Runs in your browser, nothing is saved or sent</p>
<div class="answer"><p>Type what you spent on ads, how many enquiries came, how many became confirmed bookings, and what one booking earns you. The tool shows your cost per booking and the most one enquiry can cost before you lose money. Every number is yours; we do not assume any ad price.</p></div>
<div class="tool" id="ad">
<div class="row"><div><label for="spend">Ad spend in the period (₹)</label><input id="spend" type="number" min="0" value="0"></div><div><label for="leads">Enquiries (calls or chats) from the ads</label><input id="leads" type="number" min="0" value="0"></div></div>
<div class="row"><div><label for="book">Confirmed bookings from those enquiries</label><input id="book" type="number" min="0" value="0"></div><div><label for="rev">Average bill per booking (₹)</label><input id="rev" type="number" min="0" value="0"></div></div>
<div class="row"><div><label for="mar">Profit kept per booking before ads, as % of the bill</label><input id="mar" type="number" min="0" max="100" value="0"></div><div><label>&nbsp;</label><div class="btns" style="margin-top:.3rem"><button id="adgo">Calculate</button></div></div></div>
<div class="out" id="adout">Fill in the numbers and press Calculate.</div>
</div>
<h2>How to read the result</h2>
<ul><li><b>Cost per enquiry</b> = ad spend / enquiries.</li><li><b>Cost per booking</b> = ad spend / confirmed bookings.</li>
<li><b>Profit per booking before ads</b> = average bill x profit %. Use your real profit after driver pay, fuel, toll and commission, not the bill.</li>
<li><b>Break-even cost per enquiry</b> = profit per booking x (bookings / enquiries). If you pay more than this per enquiry, the campaign loses money at your current close rate.</li>
<li><b>Profit after ads</b> = bookings x profit per booking - ad spend.</li></ul>
<h2>Before you trust the result</h2>
<ul><li>Count ad spend as what you really paid, including any tax your ad account charges.</li><li>Leave toll, parking and GST that you only pass on to the customer out of the average bill.</li><li>Use profit after driver pay, fuel and commission. Fixed costs such as EMI and insurance are not in this tool; check them separately.</li></ul>
<h2>Example with made-up numbers</h2>
<p>Spend 6,000, 40 enquiries, 8 bookings, average bill 3,000, profit 20%. Cost per enquiry 150. Cost per booking 750. Profit per booking before ads 600. Profit after ads 8 x 600 - 6,000 = -1,200. Break-even cost per enquiry is 600 x 8/40 = 120. You paid 150, so this campaign lost money. Raise the close rate with faster replies, lower the cost with better targeting, or stop it. These numbers are invented to show the sums.</p>
<p>Related: <a href="/growth/google-ads-for-taxi-travel/">Google Ads for taxi and travel</a>, <a href="/growth/meta-ads-click-to-whatsapp-travel/">Meta ads to WhatsApp</a>.</p>
<div class="cta"><h2>Count every booking, not just the ads</h2><p>SafarSync keeps your bookings, bills and payments in one place so you can see what each source really earned.</p><a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>"""
JS = """<script>(function(){var g=function(i){return +(document.getElementById(i).value)||0},f=function(n){return Math.round(n).toLocaleString('en-IN')};
document.getElementById('adgo').onclick=function(){var s=g('spend'),l=g('leads'),b=g('book'),r=g('rev'),m=g('mar')/100,pb=r*m,o=[];
o.push('Cost per enquiry: '+(l?'₹'+f(s/l):'needs enquiries'));
o.push('Cost per confirmed booking: '+(b?'₹'+f(s/b):'needs bookings'));
o.push('Profit per booking before ads: ₹'+f(pb));
o.push('Break-even cost per enquiry: '+(l?'₹'+f(pb*b/l):'needs enquiries'));
var pa=b*pb-s;o.push('Profit after ads: '+(pa<0?'-':'')+'₹'+f(Math.abs(pa))+(pa<0?' (loss)':''));
document.getElementById('adout').textContent=o.join('\\n');};})();</script>"""
PAGE = {"path": "/tools/ad-break-even-calculator/", "title": "Ad Break-Even Calculator for Taxi and Travel Businesses | SafarSync",
        "description": "Work out cost per booking and the most one enquiry can cost before ads lose you money. Free, runs in your browser, uses only your own numbers.",
        "crumbs": [("Home", "/"), ("Growth", "/growth/")], "crumb_name": "Ad break-even calculator", "body": BODY, "script": JS, "priority": "0.8",
        "ld": [{"@type": "WebApplication", "@id": D + "/tools/ad-break-even-calculator/#app", "name": "Ad break-even calculator", "url": D + "/tools/ad-break-even-calculator/", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "publisher": {"@id": D + "/#organization"}}]}
