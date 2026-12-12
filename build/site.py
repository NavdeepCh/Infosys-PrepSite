from pathlib import Path
import json, re, copy, random
from html import escape as e
from study import roles,quiz,interview
from lessons import lessons
bank=json.load(open('build/bank.json'))
base='https://infytrack.vercel.app'
urls=[]
def slug(t):return re.sub('[^a-z0-9]+','-',t.lower()).strip('-')
def short(r):return r.upper().replace('-',' ')
def role(r):return '/infosys-'+r+'-preparation'
def prob(i):return '/problems/'+slug(bank[i-1]['title'])
def link(url,label,cl='btn'):return f'<a class="{cl}" href="{url}">{label} <span aria-hidden="true">→</span></a>'
def options(items):return ''.join(f'<option value="{e(k)}">{e(v)}</option>' for k,v in items)
def select(id,caption,items):return f'<select id="{id}" aria-label="{caption}"><option value="">{caption}</option>{options(items)}</select>'
nav={'/':'Home','/coding-problems':'Problems','/mock-tests':'Mock tests','/aptitude':'Quiz','/interview':'Interview','/guide':'Guide'}
def page(path,title,desc,html,kind='WebPage'):
 assert path not in urls
 urls.append(path)
 tag=title+' | InfyTrack'
 url=base+path
 schema={'@context':'https://schema.org','@type':kind,'name':title,'url':url,'description':desc,'inLanguage':'en','isPartOf':{'@type':'WebSite','name':'InfyTrack','url':base+'/'}}
 menu=''.join(f'<a href="{u}" class="{"active" if path==u else ""}">{l}</a>' for u,l in nav.items())
 out=Path('index.html' if path=='/' else path[1:]+'.html')
 out.parent.mkdir(exist_ok=True)
 out.write_text(f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tag)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(tag)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{base}/cover.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/mark.svg"><link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script><script type="application/ld+json">{json.dumps(schema)}</script></head>
<body><a class="skip" href="#main">Skip to content</a><header><div class="wrap bar"><a class="brand" href="/"><img src="/mark.svg" width="33" height="33" alt="">InfyTrack</a><nav>{menu}</nav><a class="profile" href="/portal">Student portal →</a></div></header>
<main id="main" class="wrap">{html}</main><footer><div class="wrap"><b>InfyTrack</b> · Independent student resource. Unaffiliated with Infosys.<br>Practice progress and notes stay in this browser. <a href="/portal">Existing cloud profiles</a> are separate. <a href="/guide">Sources &amp; scope</a></div></footer></body></html>''')
def intro(tag,h,sub):
 return f'<div class="intro"><small>{tag}</small><h1>{e(h)}</h1><p>{e(sub)}</p></div>'
def routeids(r):return sum((a[2] for a in roles[r][3]),[])
def matches(q):
 i=q['id']
 return [r for r in roles if i in routeids(r) or short(r) in q['roles'] or ('SP' in q['roles'] and (r=='sp-l1' and i<=75 or r=='sp-l2' and i>=36 or r=='sp-l3' and i>75))]
def rows(ids,full=False):
 h=''
 for i in ids:
  q=bank[i-1]
  diff=q['difficulty']
  attrs=f'data-roles="{" ".join(matches(q))}" data-diff="{diff}" data-topic="{e(q["topic"])}" data-code="{int(i in lessons)}" data-key="{e(q["desc"]+" "+q["approach"]+" "+q["platform"]+" "+q["lcName"])}"' if full else ''
  h+=f'''<div class="row" data-id="{i}" {attrs}><button class="check" data-solve="{i}" aria-label="Mark {e(q['title'])} solved"></button><a href="{prob(i)}">{e(q['title'])}{' <em>Python</em>' if i in lessons else ''}</a><span class="topic">{e(q['topic'])}</span><span class="level {diff}">{diff}</span><button data-save="{i}" aria-label="Bookmark {e(q['title'])}"><svg width="17" height="20" viewBox="0 0 20 22"><path d="M4 3H16V19L10 15L4 19Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg></button></div>'''
 return '<div class="rows">'+h+'</div>'
def cards():
 h=''
 for n,(r,(name,focus,*_)) in enumerate(roles.items()):
  icon=['M4 7 12 3 20 7 12 11Z M4 7V16L12 21 20 16V7 M12 11V21','M8 5 2 12 8 19 M16 5 22 12 16 19 M14 3 10 21','M3 19 12 5 21 19Z M8 12H16','M2 8 12 3 22 8 12 13Z M2 12 12 17 22 12 M2 16 12 21 22 16','M12 2 15 9 22 12 15 15 12 22 9 15 2 12 9 9Z'][n]
  h+=f'<a class="card c{n}" href="{role(r)}"><div><svg width="24" height="24" viewBox="0 0 24 24" stroke="currentColor" fill="none" stroke-width="1.8" stroke-linejoin="round"><path d="{icon}"/></svg><span>→</span></div><strong>{short(r)}</strong><b>{name.split(" L")[0]}</b><p>{focus}</p></a>'
 return '<div class="cards">'+h+'</div>'
page('/','Infosys Preparation for SE, DSE & SP L1, L2, L3','Study for Infosys SE, DSE and Specialist Programmer L1, L2 and L3 with 105 coding problems, timed mocks, aptitude quizzes and interview practice.',f'''
<section class="hero"><img src="/summit.svg" alt=""><div><small><i></i> Infosys placement prep</small><h1>Prepare for Infosys.<br><span>One role at a time.</span></h1>
<p>Choose a study path, solve coding problems and run a timed mock before your assessment.</p>
<div class="actions">{link('#paths','Choose your path')}{link('/coding-problems','Explore 105 problems','plain')}</div></div></section>
<section id="paths"><div class="line"><h2>Choose your role</h2><a href="/guide">Compare roles →</a></div>{cards()}</section>
<section><div class="line"><h2>Practice picks</h2><a href="/coding-problems">All problems →</a></div>{rows([3,8,36,43,84])}</section>
<div class="split"><article><small>Before the test</small><h2>How should I start?</h2><p>Try a worked problem without opening the solution. If you can explain why it works, mark it solved. Bookmark anything you want to retry.</p>{link('/aptitude','Take the skills quiz','plain')}</article><article><small>After the test</small><h2>Prepare for the interview</h2><p>Walk through a project, write a SQL query and defend a choice of algorithm. Compare your spoken answer with the discussion points.</p>{link('/interview','Practice interviews','plain')}</article></div>''')
allroles=[(r,short(r)) for r in roles]
page('/coding-problems','Infosys Coding Problems for SE, DSE and SP','Search 105 coding exercises by topic, role and difficulty. Review solution strategies, complexity and worked Python examples for Infosys preparation.',intro('Practice library','Coding problems','Search by title, platform or technique. Tick a problem when solved, or bookmark it to revisit.')+f'''
<div class="tools"><input type="search" id="search" placeholder="Search problems, e.g. binary search" aria-label="Search problems">{select('role','All roles',allroles)}{select('topic','All topics',[(t,t) for t in sorted(set(q['topic'] for q in bank))])}{select('diff','Difficulty',[(d,d) for d in ['Easy','Medium','Hard']])}{select('status','All problems',[('saved','Bookmarked'),('done','Solved'),('todo','Unsolved'),('code','Python solutions')])}<button id="clear">Reset</button></div>
<p id="count" role="status"></p>'''+rows(range(1,106),True),'CollectionPage')
for r,(name,focus,goal,steps,mock,mins) in roles.items():
 plan=''.join(f'<section><small>Week {j+1}</small><h2>{t}</h2><p>{desc}</p>{rows(ids)}</section>' for j,(t,desc,ids) in enumerate(steps))
 page(role(r),f'Infosys {short(r)} Preparation – {name}',f'{goal} Follow a three-week Infosys {short(r)} plan with 12 coding drills, interview revision and a {mins}-minute practice mock.',intro(f'{short(r)} / 3-week plan','Infosys '+name,goal)+f'''<article><small>Track progress</small><h2 id="progress">12 practice problems</h2><progress max="12" value="0"></progress><p>Use four days each week for the problems below. On day five, retry the hardest one without hints. These are suggested training goals. Check your invitation for the actual format.</p><div class="actions">{link('/mock-tests?role='+r,str(mins)+' min mock')}{link('/aptitude' if r=='se' else '/interview','Review fundamentals','plain')}</div></article>{plan}<div class="actions">{link('/coding-problems?role='+r,'More '+short(r)+' problems')}{link('/guide','Hiring guide','plain')}</div>''')
for q in bank:
 i=q['id']
 tags=' · '.join(f'<a href="{role(r)}">{short(r)}</a>' for r in matches(q))
 assert tags,i
 worked='<h2>Example</h2><p>'+e(q['example'])+'</p>' if 'example' in q else ''
 if i in lessons:
  example,why,cases,code=lessons[i]
  env={}
  exec(code,env)
  for args,result in cases:assert env['solve'](*copy.deepcopy(args))==result,i
  tests=''.join(f'<li><code>{e(str(args))} → {e(str(result))}</code></li>' for args,result in cases)
  worked=f'<h2>Worked example</h2><p>{e(example)}</p><details><summary>Python solution and test cases</summary><p>{e(why)}</p><pre>{e(code)}</pre><h3>Arguments → expected result</h3><ul>{tests}</ul></details>'
 practice=link(q['leetcode'],'Practice on '+q['platform']) if q['leetcode'] else ''
 content=intro(f'<a href="/coding-problems">Problems</a> / {q["difficulty"]} / {e(q["topic"])}',q['title'],q['desc'])
 page(prob(i),q['title']+' – Infosys practice',q['desc']+' Review the approach and complexity for '+', '.join(map(short,matches(q)))+' practice.',content+f'''<div class="actions">{practice}<button data-solve="{i}">Mark solved</button><button data-save="{i}">Bookmark</button></div><article><small>Exercise {i} / 105</small><h2>Plan your solution</h2>
<p>Write your approach or code here. Check it by hand or in your IDE. Notes save on this device.</p><textarea data-note="{i}" aria-label="Solution notes" spellcheck="false" placeholder="Start with a small input…"></textarea>
<details><summary>Hint and complexity</summary><p>{e(q['approach'])}</p><b>Time {e(q['time'])} · Space {e(q['space'])}</b></details>{worked}</article>
<p>Suggested paths &nbsp; {tags}</p>{link(prob(i%105+1),'Next problem','plain')}''','LearningResource')
mocks=''
for r,(name,focus,goal,steps,ids,mins) in roles.items():
 tasks=''.join(f'''<article><small>Problem {j+1}</small><h2>{e(bank[i-1]['title'])}</h2><p>{e(bank[i-1]['desc'])}</p><textarea aria-label="Answer {j+1}" data-note="mock-{r}-{i}" spellcheck="false" placeholder="Draft your solution or paste it from your IDE"></textarea><label><input type="checkbox" data-ready="{r}-{i}"> Solved independently</label><p class="review"><a href="{prob(i)}">Review approach →</a></p></article>''' for j,i in enumerate(ids))
 mocks+=f'<div data-mock="{r}" data-min="{mins}" hidden><h2>{name} · {len(ids)} problems · {mins} min</h2><p>{focus}</p><div class="clock"><output></output><button class="btn start">Start mock</button><button class="finish" hidden>Finish &amp; review</button></div><div class="tasks" hidden>{tasks}</div></div>'
page('/mock-tests','Infosys Mock Tests for SE, DSE and SP L1–L3','Try five timed coding practice sets with saved drafts and self-review. Choose a 45 to 180 minute session by Infosys role.',intro('Timed practice','Coding mock tests','Independent training sets with suggested durations. Use your own compiler. Mark each solution you tested successfully for a self-assessed score. The timer continues if you leave.')+f'<section><select id="choose" aria-label="Mock role">{options(allroles)}</select>{mocks}</section><p>For SE, also complete the <a href="/aptitude">aptitude and pseudocode quiz</a>. Drafts stay on this device until you restart that set.</p>')
rng=random.Random(19)
h=''
for i,line in enumerate(quiz):
 group,prompt,*answers,why=line.split('|')
 correct=answers[0]
 rng.shuffle(answers)
 choices=''.join(f'<label><input type="radio" name="q{i}" value="{int(ans==correct)}"> {e(ans)}</label>' for ans in answers)
 h+=f'<fieldset><legend>{i+1} · {group}</legend><h3>{e(prompt)}</h3>{choices}<p hidden><b>{e(correct)}</b> · {e(why)}</p></fieldset>'
page('/aptitude','Infosys Aptitude, Reasoning and Pseudocode Quiz','Practice 20 questions on arithmetic, reasoning, English, pseudocode, algorithms and core CS with instant scoring and explained answers.',intro('20 questions','Aptitude and CS quiz','Aim for 20 minutes. Submit to see your score and the reasoning behind each answer. Unanswered questions score zero.')+f'<form id="quiz"><h2 role="status" tabindex="-1"></h2>{h}<button class="btn">Check answers</button><button type="reset">Retry</button></form>')
h=''
for line in interview:
 group,prompt,answer=line.split('|')
 h+=f'<details><summary><small>{group}</small>{e(prompt)}</summary><p>{e(answer)}</p></details>'
page('/interview','Infosys Technical Interview Questions and Answers','Rehearse 14 interview questions with answers on Java, SQL, operating systems, networking, DSA and explaining a project.',intro('Technical round','Interview practice','Answer each question aloud in 60 seconds. Open the answer, identify one missed point and try again with an example.')+h)
page('/guide','Infosys SE vs DSE vs SP Levels and HackWithInfy Guide','Compare Infosys preparation paths and read original recruitment notices, HackWithInfy sample questions and candidate experiences.',intro('Research notes · 12 December 2026','Which Infosys role should I prepare for?','Use the role on your invitation. If you are still exploring, start with SE fundamentals and try the DSE window problems before moving to advanced tracks.')+cards()+'''
<article><h2>What do L1, L2 and L3 refer to?</h2><p>The <a href="https://hub.rgukt.ac.in/hub/notice/download/notice.upload_attach.8af5b11b1984086f.496e666f73797320526563727569746d656e74204e6f74696669636174696f6e2d4261746368203230323420262032303235202d2030312e30342e323032362e706466.pdf#page=1">RGUKT Basar placement notice dated 1 April 2026</a> lists three Specialist Programmer trainee levels and a separate Digital Specialist Engineer role. That notice covers 2024 and 2025 graduates and describes a virtual assessment followed by an in-person assessment and interview for shortlisted candidates. Check your own batch notice for eligibility.</p>
<h2>How should I use the practice levels?</h2><p>For SE, start with arithmetic, reading and tracing loops. For DSE, work on reducing repeated computation. For SP, use L1 to test graph modeling, L2 to practice optimization and L3 to combine techniques. This progression is our study recommendation. The labels do not establish hiring cutoffs.</p>
<h2>Is HackWithInfy the same as a campus drive?</h2><p><a href="https://www.infosys.com/careers/hackwithinfy.html">HackWithInfy</a> is a coding competition with its own eligibility and rounds. Use the <a href="https://www.infosys.com/careers/hackwithinfy/2026/sample-questions_hwi.pdf">official 2026 sample PDF</a> to practice interpreting long statements. For the layered graph example, first write down how the layer change affects the cost of a single edge. Then decide what information must travel with a path.</p>
<h2>What should I expect in interviews?</h2><p>Infosys describes live coding in its <a href="https://www.infosys.com/careers/power-programmers.html">Power Programmers overview</a>. Rehearse explaining a solution before writing it. Use this <a href="https://www.geeksforgeeks.org/interview-experiences/infosys-interview-experience-for-systems-engineer-trainee/">SE candidate account</a> and <a href="https://leetcode.com/discuss/post/8433956/infosys-specialist-programmer-l3-intervi-mes3/">SP L3 candidate account</a> as individual experiences. Timings and question counts can vary.</p>
<h2>Are these previous-year questions?</h2><p>The bank contains practice exercises and related external problems. We do not claim they appeared in a specific assessment. Check external constraints and function signatures before submitting. No number of solved questions guarantees selection.</p></article>''')
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{base}{p}</loc></url>\n' for p in urls)+'</urlset>')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
portal=Path('portal.html')
s=portal.read_text()
s=s[:s.index('const questionsData = ')]+ 'const questionsData = '+json.dumps([dict(q,leetcode=q['leetcode'] or prob(q['id'])) for q in bank],ensure_ascii=False,indent=2)+';\n        '+s[s.index('// end bank'):]
portal.write_text(s)
print(len(urls),'pages')
