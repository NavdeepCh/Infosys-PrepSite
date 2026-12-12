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
 if(one('#progress')){
  one('progress:not(#path-bar)').value=completed;
  one('#progress').textContent=completed+' of '+rows.length+' solved';
 }
 updatePath();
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
window.addEventListener('pageshow',()=>{
 for(const box of all('[data-step]'))box.checked=!!store.get('step'+box.dataset.step);
 countSteps();
});
for(const box of all('[data-step]')){
 box.checked=!!store.get('step'+box.dataset.step);
 box.onchange=()=>{store.set('step'+box.dataset.step,box.checked?'1':'');countSteps()};
}
function updatePath(){
 if(!one('#path-bar'))return;
 const rows=all('.row');
 const checked=all('[data-step]:checked').length+rows.filter(row=>store.get('solve'+row.dataset.id)).length;
 const total=all('[data-step]').length+rows.length;
 const percent=Math.round(checked*100/total);
 one('#path-status').textContent=percent+'% complete · '+checked+' of '+total+' tasks';
 one('#path-bar').value=percent;
}
function countSteps(){
 updatePath();
 const label=one('#course-count');
 if(label)label.textContent=all('[data-step]:checked').length+' / '+all('[data-step]').length+' lessons reviewed on this device';
}
countSteps();
const quiz=one('#quiz'),fields=all('[data-group]'),roleSelect=one('#set-role'),visible=()=>fields.filter(f=>!f.hidden);
function countAnswers(){
 if(quiz)one('#answered').textContent=visible().filter(f=>one(':checked',f)).length+' / '+visible().length+' answered';
}
function applySet(){
 const role=roleSelect.value, search=one('#filter-text').value.toLowerCase().trim(),topic=one('#subject').value;
 const params=new URLSearchParams();
 if(role)params.set('role',role);
 if(topic)params.set('topic',topic);
 history.replaceState(null,'',location.pathname+(params.size?'?'+params:''));
 for(const f of fields){
  f.hidden=!!((role&&!f.dataset.tracks.split(' ').includes(role))||(topic&&f.dataset.group!==topic)||!f.textContent.toLowerCase().includes(search));
  if(!quiz)f.open=false;
 }
 one('#available').textContent=visible().length?visible().length+' questions · '+(role?roleSelect.selectedOptions[0].textContent:'All roles'):'No matches. Clear filters to see the full bank.';
 countAnswers();
}
if(roleSelect){
 roleSelect.value=query.get('role')||'';
 one('#subject').value=query.get('topic')||'';
 for(const el of [roleSelect,one('#subject'),one('#filter-text')])el.oninput=applySet;
 one('#reset-filter').onclick=()=>{
  roleSelect.value=one('#subject').value=one('#filter-text').value='';
  applySet();
 };
 applySet();
}
if(quiz){
 const result=one('h2',quiz),missed=one('#missed');
 let retry=[],graded=false;
 const lock=locked=>{
  all('.tools input,.tools select,.tools button,#quiz button.btn').forEach(b=>b.disabled=locked);
  all('#quiz input').forEach(i=>i.disabled=locked);
 };
 quiz.oninput=countAnswers;
 countAnswers();
 quiz.onsubmit=event=>{
  event.preventDefault();
  if(graded||!visible().length)return;
  retry=[];
  const stats={};
  for(const field of visible()){
   const correct=one(':checked',field)?.value==='1';
   if(!correct)retry.push(field);
   field.className=correct?'right':'wrong';
   one('p',field).hidden=false;
   const pair=stats[field.dataset.group]??=[0,0];
   pair[0]+=Number(correct);pair[1]++;
  }
  const score=(visible().length-retry.length)+' / '+visible().length+' correct';
  result.textContent=score;
  one('#breakdown')?.remove();
  const breakdown=document.createElement('p');
  breakdown.id='breakdown';
  breakdown.textContent=Object.entries(stats).map(([g,p])=>g+' '+p.join('/')).join(' · ');
  result.after(breakdown);
  store.set('lastQuiz'+location.pathname,score+' · '+breakdown.textContent);
  graded=true;lock(true);missed.hidden=!retry.length;
  result.focus();result.scrollIntoView();
 };
 function resetSet(onlyMissed){
  graded=false;lock(false);
  result.textContent='Practice questions';one('#breakdown')?.remove();
  missed.hidden=true;
  for(const f of fields){
   f.className='';one('p',f).hidden=true;
   all('input',f).forEach(i=>i.checked=false);
   f.hidden=onlyMissed&&!retry.includes(f);
  }
  if(roleSelect&&!onlyMissed)applySet();
  if(onlyMissed&&roleSelect)one('#available').textContent=retry.length+' questions to retry';
  countAnswers();
  quiz.scrollIntoView();
 }
 quiz.onreset=ev=>{ev.preventDefault();resetSet(false)};
 missed.onclick=()=>resetSet(true);
 const previous=store.get('lastQuiz'+location.pathname);
 if(previous){
  const p=document.createElement('p');
  p.textContent='Previous attempt · '+previous;
  quiz.before(p);
 }
}
if(one('#pick')){
 let prev,timer;
 function resetPanel(){
  clearInterval(timer);one('#rehearse').textContent='';
  one('#reveal').hidden=one('#allq').hidden=true;
  applySet();
 }
 one('#allq').onclick=resetPanel;
 for(const el of [roleSelect,one('#subject'),one('#filter-text')])el.oninput=resetPanel;
 one('#reset-filter').addEventListener('click',resetPanel);
 one('#pick').onclick=()=>{
  resetPanel();
  let pool=visible();
  if(!pool.length)return;
  if(pool.length>1)pool=pool.filter(q=>q!==prev);
  prev=pool[Math.floor(Math.random()*pool.length)];
  fields.forEach(f=>f.hidden=f!==prev);
  one('#reveal').hidden=one('#allq').hidden=false;
  const until=Date.now()+90000;
  function tick(){
   const left=Math.ceil((until-Date.now())/1000);
   one('#rehearse').textContent=left>0?'Speak for up to '+left+' seconds.':'Time to compare your answer.';
   if(left<=0)clearInterval(timer);
  }
  timer=setInterval(tick,500);tick();
  one('#reveal').onclick=()=>{clearInterval(timer);prev.open=true;one('#rehearse').textContent='Compare your answer. What would you add?'};
 };
}
if(one('#essay')){
 const essay=one('#essay'),begin=one('#begin'),end=one('#untimed'),key='writtenEnd';
 const count=()=>one('#words').textContent=essay.value.trim().split(/\s+/).filter(Boolean).length+' words';
 essay.addEventListener('input',count);count();
 let interval;
 function showTime(){
  const deadline=Number(store.get(key));
  const sec=Math.ceil((deadline-Date.now())/1000);
  begin.hidden=sec>0;end.hidden=!begin.hidden;
  one('#exam-time').textContent=sec>0?Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0'):deadline?'Time up · review your answers':'45:00';
  if(sec<=0)clearInterval(interval);
 }
 function start(){interval=setInterval(showTime,500);showTime()}
 begin.onclick=()=>{store.set(key,Date.now()+2700000);start()};
 end.onclick=()=>{store.set(key,'');showTime()};
 start();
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
   all('textarea,input,.stub',panel).forEach(el=>el.disabled=!active);
   clock.textContent=active?Math.floor(remaining/60)+':'+String(remaining%60).padStart(2,'0'):deadline?'Self-score: '+checks.filter(c=>c.checked).length+' / '+checks.length:'';
   if(!active){clearInterval(interval);all('.stop:not([hidden])',panel).forEach(b=>b.click())}
   all('.run',panel).forEach(b=>b.hidden=!active);
  }
  start.onclick=()=>{
   if(deadline&&!confirm('Clear this set’s previous answers and restart?'))return;
   checks.forEach(c=>{c.checked=false;c.onchange()});
   all('textarea',panel).forEach(t=>{t.value='';t.oninput()});
   all('.result',panel).forEach(el=>el.hidden=true);
   deadline=Date.now()+Number(panel.dataset.min)*60000;
   store.set(key,deadline);interval=setInterval(render,1000);render();
  };
  finish.onclick=()=>{deadline=1;store.set(key,1);render()};
  interval=setInterval(render,1000);render();
 }
 choose.onchange=selectMock;selectMock();
}

if(one('.lab')){const runner=document.createElement('script');runner.src='/runner.js';document.head.append(runner)}
