from pathlib import Path
import checks
import json, re
from html import escape as e
from pages import *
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
nav={'/':'Home','/course':'Course','/coding-problems':'Problems','/mock-tests':'Mock tests','/aptitude':'Quiz','/interview':'Interview','/guide':'Guide'}
def page(path,title,desc,html,kind='WebPage'):
 assert path not in urls
 urls.append(path)
 tag=title+' | InfyTrack'
 url=base+path
 schema={'@context':'https://schema.org','@type':kind,'name':title,'url':url,'description':desc,'inLanguage':'en','isPartOf':{'@type':'WebSite','name':'InfyTrack','url':base+'/'}}
 if kind=='Course':
  schema.update(provider={'@type':'Organization','name':'InfyTrack','url':base+'/'},isAccessibleForFree=True,hasPart=[{'@type':'LearningResource','name':m[1],'url':base+unit(j)} for j,m in enumerate(modules,1)])
 menu=''.join(f'<a href="{u}" class="{"active" if path==u else ""}">{l}</a>' for u,l in nav.items())
 out=Path('index.html' if path=='/' else path[1:]+'.html')
 out.parent.mkdir(exist_ok=True)
 out.write_text(f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tag)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(tag)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:image" content="{base}/cover.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/mark.svg"><link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script><script type="application/ld+json">{json.dumps(schema)}</script></head>
<body><a class="skip" href="#main">Skip to content</a><header><div class="wrap bar"><a class="brand" href="/"><img src="/mark.svg" width="28" height="28" alt=""><span>Infy<span style="color:#2563eb">Track</span></span></a><nav>{menu}</nav><a class="profile" href="/portal">Student portal →</a></div></header>
<main id="main" class="wrap">{html}</main><footer><div class="wrap"><b>InfyTrack</b> · Independent student resource. Unaffiliated with Infosys.<br>Study progress and notes stay in this browser. <a href="/portal">Existing cloud profiles</a> are separate. <a href="/guide">Sources &amp; scope</a></div></footer></body></html>''')
def intro(tag,h,sub):
 return f'<div class="intro"><small>{tag}</small><h1>{e(h)}</h1><p>{e(sub)}</p></div>'
def routeids(r):return sum((a[2] for a in roles[r][3]),[])
def matches(q):
 i=q['id']
 return [r for r in roles if i in routeids(r) or i in paths[r][5] or short(r) in q['roles'] or ('SP' in q['roles'] and (r=='sp-l1' and i<=75 or r=='sp-l2' and i>=36 or r=='sp-l3' and i>75))]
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
page('/','Infosys Preparation for SE, DSE & SP L1, L2, L3','Study for Infosys SE, DSE and Specialist Programmer L1, L2 and L3 with 105 runnable Python problems, 23 lessons, timed mocks and technical interviews.',f'''
''')
allroles=[(r,short(r)) for r in roles]
page('/coding-problems','Infosys Coding Problems for SE, DSE and SP','Search 105 coding exercises by topic, role and difficulty. Review solution strategies, complexity and worked Python examples for Infosys preparation.',intro('Practice library','Coding problems','Run Python samples, read worked answers and bookmark problems. Search by title, platform or technique.')+f'''
<div class="tools"><input type="search" id="search" placeholder="Search problems, e.g. binary search" aria-label="Search problems">{select('role','All roles',allroles)}{select('topic','All topics',[(t,t) for t in sorted(set(q['topic'] for q in bank))])}{select('diff','Difficulty',[(d,d) for d in ['Easy','Medium','Hard']])}{select('status','All problems',[('saved','Bookmarked'),('done','Solved'),('todo','Unsolved'),('code','Python solutions')])}<button id="clear">Reset</button></div>
<p id="count" role="status"></p>'''+rows(range(1,106),True),'CollectionPage')

page('/course','Infosys Preparation Course for SE, DSE and SP','Learn from the basics with 23 lessons, five role plans, 105 runnable Python practice problems, written assessment drills and interview answers.',intro('Independent course · Free guest access','Infosys preparation course','Start with a role. Follow its rounds, learn each topic and solve problems here. Checkboxes, notes and practice scores stay in this browser.')+cards()+'''<article><h2>How to study</h2><p>Begin with a baseline quiz. Pick the weakest topic and read its worked example. Reproduce the solution with the explanation closed. Revisit errors the next day and use timed practice after you can solve without hints.</p><div class="actions"><a class="btn" href="/aptitude">Take a diagnostic quiz</a><a href="/guide">Hiring routes and sources</a></div></article><h2>All lessons</h2><p id="course-count"></p>'''+lessonlist(range(1,len(modules)+1))+'<h2>Practice by round</h2>'+selection('',[('/written-practice','Written test and essay'),('/coding-problems','105 coding labs'),('/mock-tests','Timed mocks'),('/interview','Technical and HR panel')]),'Course')
for j,(topic,title,explain,trace,ask,answer,ids) in enumerate(modules,1):
 targets=[(role(r),short(r)) for r in roles if j in paths[r][0]]
 page(unit(j),title+' – Infosys placement lesson',explain[:153].rsplit(' ',1)[0]+'…',intro(f'<a href="/course">Course</a> / Lesson {j:02} of {len(modules)}',title,explain)+f'''<article><h2>Work through the example</h2><p>{e(trace)}</p><h3>Check your understanding</h3><p>{e(ask)}</p><details><summary>Compare your answer</summary><p>{e(answer)}</p></details><label><input type="checkbox" data-step="lesson{j}"> I can explain the example myself</label></article><h2>Apply the idea</h2>'''+(rows(map(int,ids.split(','))) if ids[0].isdigit() else selection("",[("/interview?topic="+ids,"Interview questions on "+topic)]+([("/aptitude?topic="+ids,"Test yourself")] if ids!="HR" else [])))+selection('',targets)+f'<div class="actions">{link(unit(j+1) if j<len(modules) else "/interview","Next lesson" if j<len(modules) else "Rehearse interviews")}</div>','LearningResource')
for r,(name,focus,goal,steps,mock,mins) in roles.items():
 plan=''.join(f'<section><small>Week {j+1}</small><h2>{t}</h2><p>{desc}</p>{rows(ids)}</section>' for j,(t,desc,ids) in enumerate(steps))
 page(role(r),f'Infosys {short(r)} Preparation – {name}',f'{name} rounds, study topics, practice questions, mock tests, worked Python solutions and technical interview preparation.',intro(f'{short(r)} / Role guide','Infosys '+name,goal)+study(r)+f'''<article><small>Three-week core plan</small><h2 id="progress">12 practice problems</h2><progress aria-label="Core coding progress" max="12" value="0"></progress><p>Use four days each week for coding. On day five, retry your hardest question without hints. The progress bar counts these 12 core problems.</p><div class="actions">{link('/written-practice' if r=='se' else '/mock-tests?role='+r,'Written practice' if r=='se' else str(mins)+' min practice mock')}{link('/coding-problems?role='+r,'Full role bank','plain')}</div></article>{plan}'''+finish(r,prob))
for q in bank:
 i=q['id']
 tags=' · '.join(f'<a href="{role(r)}">{short(r)}</a>' for r in matches(q))
 assert tags,i
 content=intro(f'<a href="/coding-problems">Problems</a> / {q["difficulty"]} / {e(q["topic"])}',q['title'],q['desc'])
 page(prob(i),q['title']+' – Infosys practice',q['title']+' with a worked Python solution, sample tests, complexity and an interactive editor for Infosys '+', '.join(map(short,matches(q)))+' practice.',content+f'''<div class="actions"><button data-solve="{i}">Mark solved</button><button data-save="{i}">Bookmark</button><a href="/course">Study lessons</a></div><article><small>Exercise {i} / 105</small>{lab(i,i)}</article>
<p>Suggested paths &nbsp; {tags}</p>{link(prob(i%105+1),'Next problem','plain')}''','LearningResource')
mocks=''
rounds={r:(name,focus,ids,mins) for r,(name,focus,goal,steps,ids,mins) in roles.items()}
for r,ids in {'se':[2,12,34],'dse':[31,48,49,69],'sp-l1':[40,41,56,74],'sp-l2':[43,67,79,92],'sp-l3':[61,90,96,99]}.items():
 rounds[r+'-b']=(roles[r][0]+' · Set B','Fresh practice outside your core plan. Leave time to test boundary cases.',ids,75 if r=='se' else 180)
for r,(name,focus,ids,mins) in rounds.items():
 tasks=''.join(f'''<article><small>Problem {j+1}</small><h2>{e(bank[i-1]['title'])}</h2><p>{e(bank[i-1]['desc'])}</p>{lab(i,'mock-'+r+'-'+str(i),True)}<label><input type="checkbox" data-ready="{r}-{i}"> Solved independently</label><p class="review"><a href="{prob(i)}">Review solution →</a></p></article>''' for j,i in enumerate(ids))
 mocks+=f'<div data-mock="{r}" data-min="{mins}" hidden><h2>{name} · {len(ids)} problems · {mins} min</h2><p>{focus}</p><div class="clock"><output></output><button class="btn start">Start mock</button><button class="finish" hidden>Finish &amp; review</button></div><div class="tasks" hidden>{tasks}</div></div>'
page('/mock-tests','Infosys Mock Tests for SE, DSE and SP L1–L3','Try ten timed coding practice sets with saved drafts and self-review. Choose a 45 to 180 minute session by Infosys role.',intro('Timed practice','Coding mock tests','Run the sample checks here. Mark independently solved problems for a self-assessed score. The timer continues if you leave. These are practice durations.')+f'<p>Preparing for SE? Start with the <a href="/written-practice">written test and essay</a>.</p><section><select id="choose" aria-label="Mock role">{options([(k,short(k.removesuffix("-b"))+(" · Set B" if k.endswith("-b") else " · Set A")) for k in rounds])}</select>{mocks}</section>')
page('/aptitude','Infosys Aptitude, Reasoning and Pseudocode Quiz','Practice 105 questions on arithmetic, reasoning, English, pseudocode, programming, algorithms and core CS with scoring and explanations.',intro('105 questions · 12 topics','Aptitude and CS quiz','Choose a role, topic or search term. Check the visible set for explanations, then retry missed questions. Clear filters to access the entire bank.')+filters(x['category'] for x in questions)+quizform(questions))
page('/written-practice','Infosys SE Written Assessment and Essay Practice','Practice a timed mixed test of 30 questions plus essay prompts, a model response and a writing rubric for Systems Engineer preparation.',intro('Systems Engineer','Written test and essay','Practice arithmetic, logic, mental ability, verbal skills, basic programming and pseudocode. The essay is self-reviewed.')+written())
page('/interview','Infosys Technical and HR Interview Questions and Answers','Practice 72 questions on Java, SQL, operating systems, networking, DSA, system design, projects, puzzles and HR with answers.',intro('72 questions · Interview rounds','Technical and HR interviews','Choose your role and draw a question. Answer aloud in 90 seconds, then compare your explanation with the discussion points. Use real examples from your own work.')+qa())

page('/guide','Infosys SE vs DSE vs SP Levels and HackWithInfy Guide','Compare Infosys preparation paths and read original recruitment notices, HackWithInfy sample questions and candidate experiences.',intro('Research notes · 12 December 2026','Which Infosys role should I prepare for?','Use the role on your invitation. If you are still exploring, start with SE fundamentals and try the DSE window problems before moving to advanced tracks.')+cards()+'''
<article id="evidence"><h2>Which hiring route applies?</h2>
<h3>SE · Candidate report</h3><p>In a <a href="https://www.geeksforgeeks.org/interview-experiences/infosys-interview-experience-for-system-engineer-1/">pool-campus report updated in June 2025</a>, a candidate describes a two-hour mixed assessment followed by a technical and HR discussion. Practice the <a href="/written-practice">six skills and essay</a> in the written set. Your college may receive different instructions.</p>
<h3>SP and DSE · Recruitment notice</h3><p>The April notice below specifies three hours of programming assessment. It does not publish a guaranteed score-to-level conversion. For practice, spend 10 minutes reading, 130 coding across the most feasible tasks and 40 testing and improving. Change the split if the invitation uses separate section timers.</p>
<h2>What do L1, L2 and L3 refer to?</h2><p>The <a href="https://hub.rgukt.ac.in/hub/notice/download/notice.upload_attach.8af5b11b1984086f.496e666f73797320526563727569746d656e74204e6f74696669636174696f6e2d4261746368203230323420262032303235202d2030312e30342e323032362e706466.pdf#page=1">RGUKT Basar placement notice dated 1 April 2026</a> lists three Specialist Programmer trainee levels and a separate Digital Specialist Engineer role. That notice covers 2024 and 2025 graduates and describes a virtual assessment followed by an in-person assessment and interview for shortlisted candidates. Check your own batch notice for eligibility.</p>
<h2>How should I use the practice levels?</h2><p>For SE, start with arithmetic, reading and tracing loops. For DSE, work on reducing repeated computation. For SP, use L1 to test graph modeling, L2 to practice optimization and L3 to combine techniques. This progression is our study recommendation. The labels do not establish hiring cutoffs.</p>
<h2>Is HackWithInfy the same as a campus drive?</h2><p><a href="https://www.infosys.com/careers/hackwithinfy.html">HackWithInfy</a> describes a virtual first qualifier and an in-person second qualifier with opportunities for a pre-placement interview and a grand finale. This competition has its own eligibility and schedule. Use the <a href="https://www.infosys.com/careers/hackwithinfy/2026/sample-questions_hwi.pdf">official 2026 sample PDF</a> to practice interpreting long statements. For the layered graph example, first write down how the layer change affects the cost of a single edge. Then decide what information must travel with a path.</p>
<h2>What should I expect in interviews?</h2><p>Infosys describes live coding in its <a href="https://www.infosys.com/careers/power-programmers.html">Power Programmers overview</a>. Rehearse explaining a solution before writing it. Use this <a href="https://www.geeksforgeeks.org/interview-experiences/infosys-interview-experience-for-systems-engineer-trainee/">SE candidate account</a> and <a href="https://leetcode.com/discuss/post/8433956/infosys-specialist-programmer-l3-intervi-mes3/">SP L3 candidate account</a> as individual experiences. Timings and question counts can vary.</p>
<h2>Are these previous-year questions?</h2><p>The bank contains practice exercises and related external problems. We do not claim they appeared in a specific assessment. Check external constraints and function signatures before submitting. No number of solved questions guarantees selection.</p></article>''')
assert len(urls)==len(set(urls)) and len(bank)==len(lessons)
Path('sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{base}{p}</loc></url>\n' for p in urls)+'</urlset>')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
portal=Path('portal.html')
s=portal.read_text()
s=s[:s.index('const questionsData = ')]+ 'const questionsData = '+json.dumps([dict(q,levels=[short(r) for r in matches(q)],practice=prob(q["id"]),leetcode=q['leetcode'] or prob(q['id'])) for q in bank],ensure_ascii=False,indent=2)+';\n        '+s[s.index('// end bank'):]
portal.write_text(s)
home=Path('index.html')
metadata=home.read_text().split('<title>')[1].split('</head>')[0]
metadata=metadata.replace('<link rel="icon" href="/mark.svg"><link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script>', '')
home.write_text(s.replace('<meta name="robots" content="noindex">','').replace('<title>InfyTrack - Infosys Technical Recruitment Coding Intelligence Portal</title>', '<title>'+metadata))
print(len(urls),'pages')
