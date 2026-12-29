from demo_topics import TOPICS

D = "https://safarsync.com"
SCRIPT = r"""
<script>
(function(){
 var f=document.getElementById('demo-form'), st=document.getElementById('demo-status'), btn=document.getElementById('demo-btn');
 if(!f) return;

 var q=new URLSearchParams(location.search),A={};try{A=JSON.parse(sessionStorage.getItem('ss_attr')||'{}')}catch(x){}
 var focus=f.elements.namedItem('focusTopic');
 focus.value=q.get('focus')||'';
 if(focus.selectedIndex<0) focus.selectedIndex=0;
 var gq=function(n){return q.get(n)||A[n]||''};
 f.addEventListener('submit',function(e){
  e.preventDefault();
  if(btn.disabled) return;
  var g=function(n){return (f.elements[n].value||'').trim()};
  var name=g('name'), phone=g('phone').replace(/[^\d+]/g,''), digits=phone.replace(/\D/g,'');
  var fail=function(m,el){st.style.color='#b42318';st.textContent=m; if(el){var more=el.closest('details'); if(more) more.open=true; el.focus();} return false};
  if(name.length<2) return fail('Please enter your name.', f.elements.name);
  if(digits.length<8||digits.length>15) return fail('Please enter your WhatsApp number.', f.elements.phone);
  var email=g('email'); if(email && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return fail('That email address does not look right.', f.elements.email);
  btn.disabled=true; st.style.color=''; st.textContent='Sending…';
  var topic=focus.value, msg=[];
  if(topic) msg.push('Demo interest: '+focus.options[focus.selectedIndex].text);
  if(g('business')) msg.push('Business: '+g('business')); if(g('fleet')) msg.push('Size: '+g('fleet')); if(g('note')) msg.push(g('note'));
  fetch('https://leads.sfxsupport.com/api/leads',{method:'POST',mode:'cors',headers:{'Content-Type':'text/plain;charset=UTF-8'},
   body:JSON.stringify({product:'travel_manager',form:'safarsync_demo',topic:'Free demo',name:name,phone:phone,email:email,company:g('company'),city:g('city'),
    message:msg.join('\n'),website:g('website'),utmSource:gq('utm_source'),utmMedium:gq('utm_medium'),utmCampaign:gq('utm_campaign'),
    utmTerm:gq('utm_term'),utmContent:gq('utm_content'),gclid:gq('gclid'),referrer:document.referrer||'',pagePath:location.pathname})})
  .then(function(r){return r.json().then(function(j){
    if(!r.ok || j.ok!==true) throw new Error(j.error||'x');
    return j;
  })})
  .then(function(result){ if(!result.duplicate && !g('website') && typeof gtag==='function') gtag('event','generate_lead',{form:'safarsync_demo',demo_topic:topic||'general'});
    f.style.display='none'; document.getElementById('demo-done').style.display='block'; })
  .catch(function(err){btn.disabled=false; st.style.color='#b42318'; st.textContent='We could not confirm your request. Please try again or email founders@sfxsupport.com.'});
 });
 f.hidden=false;
})();
</script>"""
BODY = """
<h1>Book a free demo</h1>
<div class="answer"><p>Tell us your name and WhatsApp number. We’ll usually reply within one working day to arrange a free 20-minute walkthrough. Choose a topic below or ask for a general tour.</p></div>
<div class="tool">
<noscript><p>This form needs JavaScript. Please call +91-7611896026 or WhatsApp +91-9414849173 instead.</p></noscript>
<form id="demo-form" novalidate hidden>
<div class="row"><div><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required></div>
<div><label for="phone">WhatsApp number</label><input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="98290 12345" required></div></div>
<label for="focusTopic">What would you like to see?</label>
<select id="focusTopic" name="focusTopic"><option value="">A general walkthrough</option>""" + "".join(
    f'<option value="{key}">{label}</option>' for key, (label, _) in TOPICS.items()
) + """</select>
<details><summary>Add business details or a question (optional)</summary>
<div class="row"><div><label for="company">Company (optional)</label><input id="company" name="company" autocomplete="organization"></div>
<div><label for="city">City (optional)</label><input id="city" name="city" autocomplete="address-level2"></div></div>
<div class="row"><div><label for="business">What do you run?</label><select id="business" name="business"><option value="">Choose one</option><option>Taxi / cab operator</option><option>Travel agency or tour operator</option><option>Both</option><option>Something else</option></select></div>
<div><label for="fleet">How many vehicles or staff?</label><select id="fleet" name="fleet"><option value="">Choose one</option><option>1 to 5</option><option>6 to 20</option><option>21 to 50</option><option>More than 50</option></select></div></div>
<label for="email">Email (optional)</label><input id="email" name="email" type="email" autocomplete="email">
<label for="note">Anything we should know? (optional)</label><textarea id="note" name="note" rows="3"></textarea>
</details>
<div style="position:absolute;left:-9999px" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="btns"><button id="demo-btn" type="submit">Request my demo</button></div>
<p id="demo-status" role="status" style="font-size:14.5px;margin-top:.75rem"></p>
<p style="font-size:13.5px;color:#6b7085">We use these details only to contact you about SafarSync. See the <a href="/privacy/">privacy policy</a>.</p>
</form>
<div id="demo-done" style="display:none"><h2 style="margin-top:0">Thank you, we have your request.</h2><p>We will message you on WhatsApp, usually within one working day. Meanwhile, watch the <a href="/demo/">live demo</a> or read the <a href="/help/">help guides</a>.</p></div>
</div>
<p>Plans start at ₹200 a month and depend on the number of users. There’s no setup fee.</p>
<h2>Prefer to write?</h2>
<p>Email <a href="mailto:founders@sfxsupport.com">founders@sfxsupport.com</a>. A founder replies personally.</p>
"""
PAGE = {"lastmod": "2026-12-29", "path": "/book-demo/", "title": "Book a Free SafarSync Demo | Taxi and Travel Software",
        "description": "Book a free 20-minute SafarSync demo on your own kind of trips. Tell us your WhatsApp number and we reply, usually within one working day.",
        "crumbs": [("Home", "/")], "crumb_name": "Book a free demo", "priority": "0.6", "body": BODY, "script": SCRIPT}
