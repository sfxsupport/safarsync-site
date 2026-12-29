"""Known topics are shared by landing-page links and the editable demo form."""
TOPICS = {
    "booking": ("Taxi bookings and dispatch", "/taxi-booking-software/"),
    "agency": ("Travel agency bookings and accounts", "/travel-agency-software/"),
    "fleet": ("Owned and attached vehicles", "/fleet-management-software-taxi-operators/"),
    "documents": ("Vehicle document reminders", "/vehicle-document-expiry-reminders/"),
    "driver": ("Driver app", "/driver-app/"),
    "link": ("Customer booking link", "/customer-booking-link/"),
    "duty": ("Digital duty slips", "/digital-duty-slip-software/"),
}

ACTIONS = '<div class="next-step"><a href="/book-demo/">Book a free demo</a><a href="/demo/">Watch a sample trip</a></div>'

FOCUS = {url: key for key, (_, url) in TOPICS.items()}
FOCUS.update({
    "/guides/travel-quote-template/": "agency",
    "/tools/travel-quote-generator/": "agency",
    "/guides/duty-slip-format/": "duty",
    "/tools/duty-slip-template/": "duty",
})


def tailor_demo(html, path):
    if path == "/book-demo/":
        # Keep typed details and the selected topic when the sticky button is used.
        return html.replace('href="/book-demo/"', 'href="#demo-form"')
    key = FOCUS.get(path)
    if not key:
        return html
    # Apply to the header, article and mobile bar together.
    html = html.replace('href="/book-demo/"', f'href="/book-demo/?focus={key}" data-demo="{key}"')
    return html.replace('</body>', '''<script>
document.addEventListener('click',function(e){
  var a=e.target.closest('a[data-demo]');
  if(a && typeof gtag==='function') gtag('event','demo_click',{
    demo_topic:a.dataset.demo, page_path:location.pathname,
    placement:a.closest('header')?'header':a.closest('.mbar')?'mobile':'article'
  });
});
</script></body>''')
