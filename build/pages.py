from course import *
def options_for(data):
 return '<option value="">All topics</option>'+''.join(f'<option value="{e(g)}">{e(g)} ({n})</option>' for g,n in Counter(data).items())
def filters(data):
 return f'''<div class="tools"><select id="set-role" aria-label="Choose role"><option value="">All roles</option>'''+''.join(f'<option value="{k}">{k.upper().replace("-"," ")}</option>' for k in roles)+f'''</select><select id="subject" aria-label="Choose topic">{options_for(data)}</select><input id="filter-text" type="search" placeholder="Search questions" aria-label="Search questions"><button id="reset-filter">Clear filters</button></div><p id="available" role="status"></p>'''
def quizform(data):
 h=''
 for i,item in enumerate(data):
  group=item['category']
  choices=''.join(f'<label><input type="radio" name="q{i}" value="{int(j==item["correct"])}"> {e(ans)}</label>' for j,ans in enumerate(item['options']))
  correct=item['options'][item['correct']]
  tracks=' '.join(k for k,p in paths.items() if group in p[1])
  h+=f'''<fieldset data-group="{group}" data-tracks="{tracks}"><legend>{group}</legend><h3>{e(item['question'])}</h3>{choices}<p hidden><b>{e(correct)}</b> · {e(item['explanation'])}</p></fieldset>'''
 return '<form id="quiz"><h2 aria-live="polite" tabindex="-1">Practice questions</h2><div class="quizbar"><button class="btn">Check answers</button><button type="reset">Retry</button><button type="button" id="missed" hidden>Review missed</button><span id="answered"></span></div>'+h+'<button class="btn">Check answers</button></form>'
def qa():
 h=filters(x['topic'] for x in panel)+'''<div class="actions"><button id="pick" class="btn">Draw a question</button><button id="reveal" hidden>Show discussion points</button><button id="allq" hidden>Back to list</button></div><p id="rehearse" role="status"></p>'''
 for i,item in enumerate(panel):
  g=item['topic']
  tracks=' '.join(k for k,p in paths.items() if g in p[2])
  h+=f'''<details data-group="{g}" data-tracks="{tracks}"><summary><small>{g}</small>{e(item['question'])}</summary><p>{e(item['answer'])}</p><label><input type="checkbox" data-step="interview{i}"> I can answer this from memory</label></details>'''
 return h
def lab(i,key,hide=False):
 example,why,cases,code=lessons[i]
 q=BANK[i-1]
 sig='def solve('+code.split('def solve(')[1].split('):')[0]+'):'
 sample=example or q.get('example') or {
 4:'In Hi! the H adds a consonant, i adds a vowel and ! changes neither count.',
 5:'For n=3 the full sum is 6. The input sums to 4. The gap is 2.',
 7:'Starting at (0,1), advance to (1,1), (1,2), then (2,3). Record the first component before each update.',
 60:'Begin at 2. Beat the monster requiring 2, grow to 4 and take the other one.',
 61:'The length-four prefix is ab repeated twice. Length six is ab repeated three times.',
 62:'The first two values supply primes 2 and 3. Cut there. The remaining 6 supplies both by itself.',
 63:'The five valid strings are 000, 001, 010, 100 and 101. All other choices contain 11.',
 64:'Taking all three earns 10 minus two switches costing 4. Keeping just 3 and 5 earns 8.',
 65:'00, 01 and 10 have product zero. Only 11 has odd product.',
 89:'1,3,5 share a bit at each adjacent step. All four fail because 1 AND 2 is zero.',
 90:'With mask 0 only (2,1) is inverted. The four masks 0,1,2,3 give counts 1,2,1,2.',
 91:'Swap the middle pair to make 1010, then flip the leading one to zero.',
 92:'Raise each outer value twice for [3,5,3]. Reducing both gaps to one would cost six units.',
 93:'Match 2 with 3. Strength 7 is too far from the remaining 4.',
 94:'Split into [1] and [3,4]. The costs are 0 and (4−3)+1, giving 2.',
 95:'Group the first two ones so their OR costs just 1. Add the last part costing 2.',
 96:'The middle cut yields sizes 2 and 2. An outer cut gives size 1 on one side, which is not prime.',
 97:'Splitting [0] and [1] gives MEX values 1 then 0. This decreases, so use one piece.',
 98:'Only the ordered pair (2,2) has gcd strictly above one in this two-step example.',
 99:'At step zero stay at node 0. The shifted column on step one sends node 0 to node 1.'
 }[i]
 tests=''.join(f'<li><code>{e("solve"+repr(args))} → {e(repr(result))}</code></li>' for args,result in cases)
 spec=e(repr(cases),quote=True)
 guide=''
 if i in [29,30,50,71,72,103]:guide='Tree inputs use level order with None for absent children. Only real nodes receive children. '
 if i in [9,35,55,85,102]:guide='Pass node values as lists. The example converts them to linked nodes. '
 if i in [51,57,58,100]:guide='Pass one list of commands. Each command is a list containing its name and arguments. Return query results in order. '
 guide+={35:'pos is the zero-based cycle entry or −1 for no cycle.',76:'Return the number of distinct boards.',103:'Return the preorder string with # for absent nodes.',85:'k is positive.',44:'Return a zero-based peak index. For ties follow a lower-midpoint search, moving right on a rise.',101:'Return the lexicographically smallest order or an empty string for invalid input.',47:'Order by decreasing count, then increasing value.',16:'Preserve first occurrence order in the second list.',52:'Append each new batch after all existing subsets.',7:'Return the printed terms as a list.',27:'Return the length after rewriting the prefix in place.',87:'Return −1 if no mountain is possible.',86:'Each job contains start time, end time and profit. Touching intervals are compatible.',53:'Preserve group order by first appearance.',81:'Sort paths lexicographically.',3:'Return None if there is no distinct runner-up.',8:'Return −1 if absent. For multiple matches use the lower midpoint of each closed interval.',48:'Return −1 if absent.'}.get(i,'')
 detail=f'''<details><summary>Hint and complexity</summary><p>{e(q['approach'])}</p><b>Time {e(q['time'])} · Space {e(q['space'])}</b><p>Bounds describe the core algorithm, excluding input conversion and returned output unless indicated. Hash lookups assume average cost. Cache, stack and trie costs are per operation.</p></details>
<details><summary>Worked Python solution</summary><p>{e(why)}</p><pre class="reference">{e(code)}</pre><button type="button" class="use">Try reference code</button></details>'''
 return f'''<div class="lab" data-cases="{spec}"><h3>Example</h3><p>{e(sample)} {e(guide)}</p><h3>Sample checks</h3><ul>{tests}</ul>
<label for="code{key}">Python workspace · Return a value from solve</label><textarea id="code{key}" data-note="{key}" data-template="{e(sig)}" aria-label="Python solution {i}" spellcheck="false" autocapitalize="off" placeholder="{e(sig)}&#10;    # Your code"></textarea>
<div class="actions"><button type="button" class="stub">Insert signature</button><button type="button" class="btn run">Run sample checks</button><button type="button" class="stop" hidden>Stop</button></div><p>Draft saved on this device. Python loads on first run (about 13 MB). Samples check outputs only. Review complexity and edge cases separately.</p><pre class="result" role="status" hidden></pre>{'' if hide else detail}</div>'''
def written():
 return '''<article><h2>Part 1 · Mixed assessment</h2><p>Practice format based on the subjects in a candidate report. Allocate 30 minutes for these questions and 15 for the essay. This is a shortened practice set. Your invitation controls actual timings.</p><div class="clock"><output id="exam-time">45:00</output><button id="begin" class="btn">Begin timed attempt</button><button id="untimed" hidden>End timer</button></div>'''+quizform([q for g in paths['se'][1] for q in [x for x in questions if x['category']==g][:5]])+'''</article><article><h2>Part 2 · Essay practice</h2><p>Choose a prompt. Spend two minutes outlining your position, two reasons, an objection and a response. Write 150–200 words, then check agreement and transitions. The target length is for practice.</p><ol><li>Should colleges allow AI tools during programming assignments?</li><li>Does remote work help new graduates learn?</li><li>Should attendance matter when assessing practical skills?</li><li>Would a paperless campus exclude some students?</li><li>Should final projects be assessed by teams or individuals?</li></ol>
<textarea data-note="essay" id="essay" aria-label="Practice essay"></textarea><p id="words"></p>
<details><summary>Read a model response for prompt one</summary><p>Colleges should allow AI tools on programming assignments when students show how they checked the output. Employers expect graduates to learn new tools, and a classroom gives them a place to discover where those tools fail.</p><p>Consider a program that finds the second largest distinct value. A generated answer might pass a simple example but return the largest value twice when two scores tie. Asking students to test duplicate scores, negative values and a list with one element makes their reasoning visible.</p><p>There is a fair objection. A student can submit a polished solution without understanding it. A short demonstration can reduce that risk. The instructor can change one requirement and ask the student to predict the result, adjust the code and explain the time cost.</p><p>I would therefore allow assistance on take-home work, require a brief disclosure and keep some supervised exercises. This combination rewards experimentation while giving teachers direct evidence that each student can solve a problem independently.</p></details><h3>Self-review · one point each</h3>'''+''.join(f'<label><input type="checkbox" data-step="essay{j}"> {x}</label>' for j,x in enumerate(['I stated a position in the opening.','I supported it with a specific example.','I considered an objection fairly.','I connected the conclusion to my argument.','I checked spelling, grammar and word count.']))+'</article>'
