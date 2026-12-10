'use strict';
const q=(s,r=document)=>r.querySelector(s), qa=(s,r=document)=>Array.from(r.querySelectorAll(s));
const search=q('#search'), heading=q('#results-title'), status=q('#result-status'), groups=q('#air-groups'), clear=q('#clear-results');
const zh=document.documentElement.lang.toLowerCase().startsWith('zh');
let category='',group='';
const cats=()=>qa('[data-filter]'), groupButtons=()=>qa('[data-group]');
const catLabel=()=>cats().find(b=>b.dataset.filter===category)?.querySelector('span')?.textContent||'';
const groupLabel=()=>groupButtons().find(b=>b.dataset.group===group)?.textContent||'';
function filter(){
 if(!search)return;
 const words=search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);let count=0;
 qa('.topic-card').forEach(card=>{const match=(!category||card.dataset.cat===category)&&(!group||card.dataset.groupCard===group)&&words.every(w=>card.dataset.search.toLowerCase().includes(w));card.hidden=!match;if(match)count++;});
 q('#empty').hidden=count!==0;
 cats().forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===category)));
 groupButtons().forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.group===group)));
 if(groups)groups.hidden=category!=='air';
 if(heading)heading.textContent=category?catLabel()+(group?' · '+groupLabel():''):(zh?'科學知識條目':'Science topics');
 if(status)status.textContent=(zh?'顯示 '+count+' 篇文章':'Showing '+count+' topics')+(words.length?(zh?' · 搜尋：':' · Search: ')+search.value.trim():'');
 if(clear)clear.hidden=!(category||group||words.length);
}
function goResults(){const target=q('#featured');if(!target)return;if(heading)heading.focus({preventScroll:true});target.scrollIntoView({block:'start',behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});}
function resetFilters(scroll){category='';group='';search.value='';filter();if(scroll)goResults();}
if(search){
 search.addEventListener('input',filter);
 search.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();search.blur();goResults();}});
 cats().forEach(b=>b.addEventListener('click',()=>{category=b.dataset.filter;group='';search.value='';filter();goResults();}));
 groupButtons().forEach(b=>b.addEventListener('click',()=>{group=b.dataset.group;filter();}));
 q('#all')?.addEventListener('click',()=>resetFilters(true));
 clear?.addEventListener('click',()=>resetFilters(false));
 filter();
}
qa('[data-steps]').forEach(root=>qa('[data-step]',root).forEach(b=>b.addEventListener('click',()=>{qa('[data-step]',root).forEach(x=>x.setAttribute('aria-pressed',String(x===b)));qa('[data-panel]',root).forEach(p=>p.hidden=p.dataset.panel!==b.dataset.step);})));qa('.animate').forEach(b=>b.addEventListener('click',()=>{const playing=b.closest('figure').classList.toggle('playing');b.setAttribute('aria-pressed',String(playing));}));
const calc=q('#calc');function efficiency(ci,co,qi,qo){if(![ci,co,qi,qo].every(Number.isFinite)||ci<=0||qi<=0||co<0||qo<0)return NaN;const inlet=ci*qi,outlet=co*qo;return Number.isFinite(inlet)&&inlet>0&&Number.isFinite(outlet)?100*(1-outlet/inlet):NaN;}function update(){const values=['in','out','qin','qout'].map(id=>q('#'+id).valueAsNumber);const result=efficiency(...values);q('#eff').textContent=Number.isFinite(result)?result.toFixed(1)+'%':'—';q('#error').textContent=Number.isFinite(result)?'':calc.dataset.invalid;}if(calc){calc.addEventListener('input',update);calc.addEventListener('submit',e=>e.preventDefault());calc.addEventListener('reset',()=>setTimeout(update,0));update();}
