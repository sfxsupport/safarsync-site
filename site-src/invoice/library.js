// Examples are tab-local. Use integer paise when adding, multiplying or splitting amounts.
const workbench=document.querySelector('.workbench');
if(workbench) {
  const kind=workbench.dataset.kind;
  const form=workbench.querySelector('form');
  const result=workbench.querySelector('[data-result]');
  const bill=workbench.querySelector('[data-bill]');
  const action=workbench.querySelector('.primary');
  const feedback=workbench.querySelector('[data-feedback]');
  const money=value=>'₹'+(value/100).toLocaleString('en-IN',{minimumFractionDigits:value%100?2:0,maximumFractionDigits:2});
  function node(tag,text,cls='') {
    const element=document.createElement(tag);
    element.textContent=text;
    element.className=cls;
    return element;
  }
  function row(label,value,final=false) {
    const line=node('div','',final?'sum':'line');
    line.append(node('span',label),node('b',value));
    result.append(line);
  }
  function total(label,amount) { row(label,money(amount),true); }
  function invalid(reason) {
    result.replaceChildren(node('p',reason,'problem'));
    action.disabled=true;
  }
  function update() {
    feedback.textContent='';
    result.replaceChildren();
    bill?.replaceChildren();
    const values={};
    const lines=[];
    for(const field of form.querySelectorAll('input,select')) {
      if(!field.validity.valid || !field.value.trim()) {
        return invalid('Check '+field.labels[0].childNodes[0].textContent+'. Fill every field and use the allowed range.');
      }
      const number=field.valueAsNumber;
      const value=field.type!=='number'?field.value.trim():field.step==='0.01'?Math.round(number*100):number;
      values[field.name]=value;
      if(field.name.startsWith('line')) lines.push([field.labels[0].textContent.replace(' (₹)',''),value]);
    }
    action.disabled=false;
    const v=values;
    if(bill) {
      const amount=lines.reduce((sum,entry)=>sum+entry[1],0);
      if(v.advance>amount) return invalid('The advance is higher than the trip amount. Check both values.');
      bill.append(node('strong',v.agency),node('span',v.customer),node('b',v.trip),node('span',v.ref));
      for(const [label,value] of lines) row(label,money(value));
      if(lines.length>1) row('Trip total',money(amount));
      row('Advance received',money(v.advance));
      total('Balance due',amount-v.advance);
    } else if(kind==='outstation-fare') {
      const km=Math.max(v.distance,v.days*v.minimum);
      row('Billable distance',km+' km');
      row('Distance charge',money(km*v.rate));
      row('Driver allowance',money(v.days*v.driver));
      row('Tolls & parking',money(v.extras));
      total('Estimated fare',km*v.rate+v.days*v.driver+v.extras);
    } else if(kind==='local-package') {
      const extraKm=Math.max(v.actual-v.km,0),extraTime=Math.max(v.used-v.hours,0);
      row('Base package',money(v.base));
      row(extraKm+' extra km',money(extraKm*v.rate));
      row(extraTime+' extra hours',money(extraTime*v.hourly));
      total('Estimated fare',v.base+extraKm*v.rate+extraTime*v.hourly);
    } else if(kind==='balance-due') {
      if(v.discount>v.total) return invalid('The discount cannot exceed the original trip amount.');
      const difference=v.total-v.discount-v.advance-v.received;
      row('Revised bill',money(v.total-v.discount));
      row('Total collected',money(v.advance+v.received));
      total(difference<0?'Customer credit':difference===0?'Settled':'Balance due',Math.abs(difference));
    } else if(kind==='split-fare') {
      const due=v.total-v.advance;
      if(due<0)return invalid('The deposit exceeds the shared cost. Verify the excess before splitting.');
      const each=Math.floor(due/v.people),extra=due%v.people;
      row('Still to collect',money(due));
      if(extra) row('First '+extra+(extra===1?' guest':' guests'),money(each+1)+' each');
      total(extra?'Other '+(v.people-extra)+' · each':'Per guest',each);
    } else if(kind==='payment-reminder') {
      if(!v.amount)return invalid('There is no balance to collect.');
      const draft=node('p',v.language==='English'?
        'Hi '+v.customer+', a quick reminder that '+money(v.amount)+' is still due on invoice '+v.invoice+'. Please let us know when you’ve paid. If you’ve already paid, please share the bank reference so we can update our records. Thank you!':
        'नमस्ते '+v.customer+', इनवॉइस '+v.invoice+' के लिए '+money(v.amount)+' का भुगतान बाकी है। भुगतान करने के बाद कृपया हमें बता दें। अगर आपने पहले ही भुगतान कर दिया है, तो रिकॉर्ड अपडेट करने के लिए बैंक रेफ़रेंस भेज दें। धन्यवाद!', 'message');
      draft.lang=v.language==='English'?'en':'hi';
      result.append(draft);
    }
  }
  form.addEventListener('input',update);
  form.addEventListener('reset',()=>setTimeout(update,0));
  form.addEventListener('submit',event=>event.preventDefault());
  action.addEventListener('click', async()=>{
    if(action.hasAttribute('data-print')) return window.print();
    try {
      await navigator.clipboard.writeText(result.innerText);
      feedback.textContent='Message copied.';
    } catch {
      const selection=getSelection(), range=document.createRange();
      range.selectNodeContents(result);
      selection.removeAllRanges();
      selection.addRange(range);
      feedback.textContent='Message selected. Choose Copy to continue.';
    }
  });
  update();
}
