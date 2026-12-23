const menu = document.querySelector('.menu');
document.addEventListener('click', event => {
  if (!menu.contains(event.target) || event.target.closest('a')) menu.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.open) {
    menu.open = false;
    menu.querySelector('summary').focus();
  }
});
const editor = document.querySelector('#editor');
if(editor) {
const modal = editor.closest('dialog');
const sample = document.querySelector('#sample');
const get = name => editor.elements.namedItem(name);
const money = paise => '₹' + (paise/100).toLocaleString('en-IN', {
  minimumFractionDigits:paise % 100 ? 2 : 0, maximumFractionDigits:2,
});
const amount = name => Math.round(get(name).valueAsNumber * 100);
const output = name => sample.querySelector('[data-output="'+name+'"]');
let current = Object.fromEntries(new FormData(editor));
function calculate() {
  const balance = amount('fare')+amount('extras')-amount('advance');
  get('advance').setCustomValidity(balance < 0 ? 'Advance cannot exceed the total charges.' : '');
  for(const key of ['name','from','to']) {
    get(key).setCustomValidity(get(key).value.trim() ? '' : 'Enter a name or place.');
  }
  get('total').value = !Number.isFinite(balance) ? '—' : balance < 0 ? 'Check advance' : money(balance);
  return balance;
}
for (const button of document.querySelectorAll('[data-edit]')) {
  button.addEventListener('click', () => {
    for(const [key,value] of Object.entries(current)) get(key).value = value;
    calculate();
    modal.showModal();
  });
}
editor.addEventListener('input', calculate);
editor.addEventListener('reset', () => setTimeout(calculate,0));
document.querySelector('#cancel').onclick = () => modal.close();
editor.addEventListener('submit',event => {
  event.preventDefault();
  const balance=calculate();
  if (!editor.reportValidity()) return;
  current = Object.fromEntries(new FormData(editor));
  for (const key of ['name','from','to']) output(key).textContent = current[key].trim();
  output('date').textContent = get('date').valueAsDate.toLocaleDateString('en-IN',{
    day:'numeric',month:'short',year:'numeric',timeZone:'UTC',
  });
  for (const key of ['fare','extras','advance']) {
    output(key).textContent = (key==='advance' && amount(key) ? '− ' : '')+money(amount(key));
  }
  output('balance').textContent = money(balance);
  modal.close();
  sample.tabIndex=-1;
  sample.focus({preventScroll:true});
  sample.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
});
document.querySelector('#print').onclick = () => window.print();

}
// Only the app-hosted copy has same-origin workspace and session endpoints.
async function updateAccess() {
  const [config,session] = await Promise.all([fetch('/workspace.json'),fetch('/api/session')]);
  if (!config.ok) return;
  const {registrationMode} = await config.json();
  const signedIn = session.ok;
  const closed = registrationMode === 'closed';
  const login = document.querySelector('.account a');
  if (signedIn || closed) {
    for(const button of document.querySelectorAll('[data-trial]')) {
      button.href=signedIn?'/#/dashboard':'/sign-in';
      button.firstChild.nodeValue=signedIn?'Open workspace':'Sign in';
    }
    login.hidden=true;
  }
  const approval=document.querySelector('#approval');
  if(!approval) return;
  if (closed && !signedIn) {
    approval.textContent='New registrations are paused. Existing agencies can sign in to renew by UPI.';
    document.querySelector('.terms').textContent='New registrations are paused.';
  } else if (registrationMode==='open') {
    approval.textContent='Your 7 free days start at registration. Renew manually by UPI.';
  }
}
if(document.body.dataset.mode==='workspace') updateAccess().catch(()=>{});
