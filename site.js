'use strict';
const one=(s,el=document)=>el.querySelector(s), all=(s,el=document)=>[...el.querySelectorAll(s)];
const query=new URLSearchParams(location.search);
const store={
 get(key){try{return localStorage.getItem('infy:v2:'+key)||''}catch{return ''}},
 set(key,value){try{localStorage.setItem('infy:v2:'+key,value)}catch{if(!one('#warning'))document.body.insertAdjacentHTML('afterbegin','<p id="warning" role="alert">Browser storage unavailable. Progress cannot be saved.</p>')}}
};
function refresh(){
 for(const key of ['save','solve']){
  for(const b of all('[data-'+key+']')){
   const active=!!store.get(key+b.dataset[key]);
   b.setAttribute('aria-pressed',active);
   if(!b.closest('.row')) b.textContent=key==='save'?(active?'Bookmarked':'Bookmark'):(active?'Solved':'Mark solved');
  }
 }
 const rows=all('.row'), completed=rows.filter(row=>store.get('solve'+row.dataset.id)).length;
 if(one('progress')){
  one('progress').value=completed;
  one('#progress').textContent=completed+' of '+rows.length+' solved';
 }
 if(!one('#search'))return;
 const params=new URLSearchParams();
 for(const input of all('.tools input,.tools select'))if(input.value)params.set(input.id,input.value);
 history.replaceState(null,'',location.pathname+(params.size?'?'+params:''));
 const {role,diff,topic,status,search=''}=Object.fromEntries(params);
 let count=0;
 for(const row of rows){
  const d=row.dataset,done=store.get('solve'+d.id),saved=store.get('save'+d.id);
  const content=(row.textContent+' '+d.key+' '+d.roles.replaceAll('-',' ')+' #'+d.id).toLowerCase();
  row.hidden=!!((role&&!d.roles.split(' ').includes(role))||(diff&&diff!==d.diff)||(topic&&topic!==d.topic)||
    (status==='done'&&!done)||(status==='todo'&&done)||(status==='saved'&&!saved)||(status==='code'&&d.code!=='1')||
    !search.toLowerCase().trim().split(/\s+/).every(word=>content.includes(word)));
  if(!row.hidden)count++;
 }
 one('#count').textContent=(count?count+' of '+rows.length+' problems':'No matches. Try clearing a filter.')+' · '+completed+' solved';
}
for(const input of all('.tools input,.tools select')){
 input.value=query.get(input.id)||'';
 input.oninput=refresh;
}
one('#clear')?.addEventListener('click',()=>{all('.tools input,.tools select').forEach(i=>i.value='');refresh()});
for(const b of all('[data-save],[data-solve]')) b.onclick=()=>{
 const key=b.dataset.save?'save'+b.dataset.save:'solve'+b.dataset.solve;
 store.set(key,store.get(key)?'':'1');refresh();
};
for(const box of all('[data-note]')){
 const key='note'+box.dataset.note;
 box.value=store.get(key);
 box.oninput=()=>store.set(key,box.value);
}
refresh();
window.addEventListener('pageshow',refresh);
window.addEventListener('storage',refresh);
const quiz=one('#quiz');
if(quiz){
 const result=one('h2',quiz);
 quiz.onsubmit=event=>{
  event.preventDefault();
  let score=0;
  for(const field of all('fieldset')){
   const correct=one(':checked',field)?.value==='1';
   score+=Number(correct);
   field.className=correct?'right':'wrong';
   one('p',field).hidden=false;
   all('input',field).forEach(i=>i.disabled=true);
  }
  result.textContent=score+' / '+all('fieldset').length+' correct';
  result.focus();result.scrollIntoView();
 };
 quiz.onreset=()=>{
  result.textContent='';
  all('fieldset').forEach(f=>{f.className='';one('p',f).hidden=true});
  all('fieldset input').forEach(i=>i.disabled=false);
  window.scrollTo(0,0);
 };
}
const choose=one('#choose');
if(choose){
 let interval;
 choose.value=all('option',choose).some(o=>o.value===query.get('role'))?query.get('role'):'se';
 function selectMock(){
  clearInterval(interval);
  const role=choose.value,key='deadline'+role;
  history.replaceState(null,'','?role='+role);
  all('[data-mock]').forEach(m=>m.hidden=m.dataset.mock!==role);
  const panel=one('[data-mock="'+role+'"]'),start=one('.start',panel),finish=one('.finish',panel),clock=one('output',panel);
  let deadline=Number(store.get(key));
  const checks=all('[data-ready]',panel);
  for(const c of checks){
   c.checked=!!store.get(c.dataset.ready);
   c.onchange=()=>store.set(c.dataset.ready,c.checked?'1':'');
  }
  function render(){
   const remaining=Math.ceil((deadline-Date.now())/1000),active=remaining>0;
   start.hidden=active;
   finish.hidden=!active;
   start.textContent=deadline?'Restart set':'Start mock';
   one('.tasks',panel).hidden=!deadline;
   panel.classList.toggle('finished',!!deadline&&!active);
   all('textarea,input',panel).forEach(el=>el.disabled=!active);
   clock.textContent=active?Math.floor(remaining/60)+':'+String(remaining%60).padStart(2,'0'):deadline?'Self-score: '+checks.filter(c=>c.checked).length+' / '+checks.length:'';
   if(!active)clearInterval(interval);
  }
  start.onclick=()=>{
   if(deadline&&!confirm('Clear this set’s previous answers and restart?'))return;
   checks.forEach(c=>{c.checked=false;c.onchange()});
   all('textarea',panel).forEach(t=>{t.value='';t.oninput()});
   deadline=Date.now()+Number(panel.dataset.min)*60000;
   store.set(key,deadline);interval=setInterval(render,1000);render();
  };
  finish.onclick=()=>{deadline=1;store.set(key,1);render()};
  interval=setInterval(render,1000);render();
 }
 choose.onchange=selectMock;selectMock();
}
