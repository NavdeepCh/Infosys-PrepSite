// Loaded only after the student selects Run. The opaque iframe owns the worker.
function pythonWorker(){
 self.onmessage=async ({data})=>{
  let phase='load';
  try{
   const url='https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
   const {loadPyodide}=await import(url+'pyodide.mjs');
   const py=await loadPyodide({indexURL:url});
   phase='run';
   self.postMessage({phase});
   py.globals.set('source',data.source);
   py.globals.set('samples',data.samples);
   const message=py.runPython(`
from ast import literal_eval
from contextlib import redirect_stdout
from io import StringIO
from copy import deepcopy
cases = literal_eval(samples)
reports = []
passed = 0
for args, expected in cases:
    scope = {}
    buffer = StringIO()
    try:
        with redirect_stdout(buffer):
            exec(source,scope)
            actual = scope['solve'](*deepcopy(args))
        ok = actual == expected
        passed += int(ok)
        reports.append(('PASS' if ok else 'FAIL') + '  solve' + repr(args)[:200] + '\\nExpected ' + repr(expected)[:300] + ' · Got ' + repr(actual)[:300])
    except Exception as exc:
        reports.append('ERROR  ' + type(exc).__name__ + ' · ' + str(exc)[:400])
    if buffer.getvalue():
        reports.append(buffer.getvalue()[:400])
str(passed)+' / '+str(len(cases))+' samples passed\\n\\n'+'\\n\\n'.join(reports)
`);
   self.postMessage({message});
  }catch(err){
   self.postMessage({message:phase==='load'?'Python could not load. Check your connection and retry. The examples and worked answer remain available.':String(err).slice(0,700)});
  }
 };
}
function runnerFrame(){
 const worker=new Worker(URL.createObjectURL(new Blob(['('+pythonWorker.toString()+')()'],{type:'text/javascript'})));
 worker.onmessage=ev=>parent.postMessage(ev.data,'*');
 worker.onerror=ev=>parent.postMessage({message:ev.message+' Runner unavailable. Use the examples below or retry.'},'*');
 window.onmessage=ev=>{if(ev.source===parent)worker.postMessage(ev.data)};
}
for(const lab of document.querySelectorAll('.lab')){
 const get=selector=>lab.querySelector(selector);
 const box=get('textarea'),run=get('.run'),stop=get('.stop'),output=get('.result');
 function replace(value){
  if(box.disabled||box.value.trim()&&!confirm('Replace your current draft?'))return;
  box.value=value;box.dispatchEvent(new Event('input'));box.focus();
 }
 get('.stub').onclick=()=>replace(box.dataset.template+'\n    ');
 if(get('.use'))get('.use').onclick=()=>replace(get('.reference').textContent);
 run.onclick=()=>{
  if(box.disabled)return;
  output.hidden=false;
  if(!box.value.trim()){output.textContent='Enter a solve function first.';return}
  run.disabled=true;stop.hidden=false;
  output.textContent='Loading Python in this browser…';
  const frame=document.createElement('iframe');
  frame.hidden=true;
  frame.sandbox='allow-scripts';
  frame.srcdoc='<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src https://cdn.jsdelivr.net/pyodide/v0.27.7/full/ \'unsafe-inline\' \'unsafe-eval\' blob:; connect-src https://cdn.jsdelivr.net/pyodide/v0.27.7/full/; worker-src blob:"><script>'+pythonWorker.toString()+';('+runnerFrame.toString()+')()</script>';
  let timeout=setTimeout(()=>finish('Python load timed out. Please retry.'),90000);
  function finish(msg){
   clearTimeout(timeout);window.removeEventListener('message',listen);
   frame.remove();output.textContent=msg;stop.hidden=true;run.disabled=false;
  }
  function listen(ev){
   if(ev.source!==frame.contentWindow)return;
   if(ev.data?.phase==='run'){
    clearTimeout(timeout);output.textContent='Running samples…';
    timeout=setTimeout(()=>finish('Time limit reached. Check loop bounds and recursion.'),6000);
   }else if(typeof ev.data?.message==='string')finish(ev.data.message.slice(0,6000));
  }
  stop.onclick=()=>finish('Stopped.');
  window.addEventListener('message',listen);
  frame.onload=()=>frame.contentWindow.postMessage({source:box.value,samples:lab.dataset.cases},'*');
  lab.append(frame);
 };
}
