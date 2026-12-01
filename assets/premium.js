(function(){
 'use strict';
 const toggle=document.querySelector('.menu-toggle'),nav=document.querySelector('.header-nav');
 function closeMenu(){if(toggle&&nav){toggle.setAttribute('aria-expanded','false');nav.classList.remove('open');}}
 if(toggle&&nav){
  toggle.addEventListener('click',function(){const open=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeMenu();toggle.focus();}});
  document.addEventListener('click',function(e){if(!e.target.closest('.site-header'))closeMenu();});
  nav.querySelectorAll('a').forEach(function(a){a.addEventListener('click',closeMenu);});
 }
 const filters=document.querySelectorAll('[data-filter]');
 filters.forEach(function(b){b.addEventListener('click',function(){filters.forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});document.querySelectorAll('[data-category]').forEach(function(c){c.hidden=b.dataset.filter!=='all'&&c.dataset.category!==b.dataset.filter;});});});
 const model=document.getElementById('cust-model');
 if(model){
  const data={tr:['Geleneksel takım · paket ve teslimat bilgisi','Smart HMD · yalnızca geliştirme haberleri','Geleneksel takım fiyatı; Smart HMD dahil değildir.','Smart HMD henüz üretilmedi. Satış, ödeme veya teslimat taahhüdü yoktur.'],en:['Traditional set · package and delivery information','Smart HMD · development updates only','Traditional set price; Smart HMD is not included.','Smart HMD has not yet been manufactured. No sale, payment or delivery commitment.'],ar:['طقم تقليدي · معلومات العبوة والتسليم','Smart HMD · أخبار التطوير فقط','سعر الطقم التقليدي؛ لا يشمل Smart HMD.','لم يُصنّع Smart HMD بعد. لا يوجد بيع أو دفع أو التزام تسليم.'],ru:['Традиционный комплект · состав и поставка','Smart HMD · только новости разработки','Цена традиционного комплекта; Smart HMD не включён.','Smart HMD ещё не изготовлен. Нет продажи, оплаты или обязательства поставки.']};
  const names={'KOZA':'koza','LADİN':'ladin','MANOLYA':'manolya','ZEYTİN':'zeytin','ARDIÇ':'ardic','KEMER':'kemer','YÖRÜNGE':'yorunge','ÇAKIL':'cakil','SERVİ':'servi','YALIN':'yalin','AURA':'aura','MONOLİT':'monolit','İNCİ':'inci','PRİZMA':'prizma','OCAK':'ocak','FENER':'fener','NOMAD':'nomad'};
  const t=data[document.documentElement.lang]||data.tr;
  const requested=new URLSearchParams(location.search).get('model');
  if(requested){const norm=s=>s.toLocaleUpperCase('tr').replace(/[^A-ZÇĞİÖŞÜ0-9]/g,'');const key=norm(requested);const option=Array.from(model.options).find(o=>norm(o.value)===key||norm(o.value).includes(key));if(option)model.value=option.value;}
  function summary(){
   const hmd=model.value==='SMART-HMD';
   document.getElementById('summary-model').textContent=hmd?'NARION Smart HMD':'NARION '+model.value;
   document.getElementById('summary-package').textContent=t[hmd?1:0];
   document.getElementById('summary-status').textContent=t[hmd?3:2];
   document.getElementById('cust-package').value=t[hmd?1:0];
   const image=document.getElementById('summary-image');image.src='../gorsel/'+(hmd?'hmd-r2-tam-boy.webp':'model-narion-'+names[model.value]+'.webp');image.alt=hmd?'NARION Smart HMD':'NARION '+model.value;
  }
  model.addEventListener('change',summary);summary();
  window.narionBasariOncesi=function(){const success=document.getElementById('form-success');if(success)success.hidden=false;};
 }
})();
