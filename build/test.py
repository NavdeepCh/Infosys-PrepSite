from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
import threading, re,json
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  path=urlparse(self.path).path
  if path!='/' and '.' not in path:self.path=path+'.html'
  super().do_GET()
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
base='http://127.0.0.1:'+str(server.server_port)
urls=re.findall('<loc>https://infytrack.vercel.app(.*?)</loc>',Path('sitemap.xml').read_text())
titles=set()
links=set()
for u in urls:
 s=Path(u[1:]+'.html' if u!='/' else 'index.html').read_text()
 title=re.search('<title>(.+?)</title>',s)[1]
 assert title not in titles
 titles.add(title)
 assert s.count('<h1>')==1 and 'rel="canonical" href="https://infytrack.vercel.app'+u+'"' in s
 json.loads(re.search('application/ld\\+json">(.*?)</script>',s)[1])
 for path in re.findall('href="(/.*?)"',s):
  target=urlparse(path).path
  assert target in urls or target in ['/portal','/mark.svg','/site.css','/dashboard.css'],target
  links.add(target)
assert not set(urls)-links
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('os').getenv('CHROME_PATH'),args=['--no-sandbox'])
 p=b.new_page(viewport={'width':1360,'height':900})
 p.set_default_timeout(3000)
 errors=[]
 p.on('pageerror',lambda err:errors.append(str(err)))
 p.route('https://**/*',lambda r:r.abort())
 p.goto(base+'/')
 p.get_by_text("Continue as guest",exact=False).click()
 assert p.locator("#questionGrid>div").count()==105
 p.locator("#questionGrid button").first.click()
 assert p.inner_text("#navProgressCount")=="1 Solved"
 p.locator("#questionGrid button").first.click()
 p.evaluate("window.scrollTo({top:0,behavior:'instant'})")
 p.screenshot(path='/tmp/desktop.png')
 p.set_viewport_size({'width':390,'height':844})
 p.screenshot(path='/tmp/mobile.png')
 for path in urls:
  p.goto(base+path)
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),path
 p.goto(base+'/coding-problems')
 p.fill('#search','binary search')
 assert p.locator('.row:visible').count()>0
 p.click('#clear')
 p.select_option('#status','code')
 assert p.locator('.row:visible').count()==14
 p.click('[data-solve="3"]')
 p.click('[data-save="3"]')
 p.reload()
 p.select_option('#status','saved')
 assert p.locator('.row:visible').count()==1
 p.goto(base+'/infosys-se-preparation')
 assert '1 of 12' in p.inner_text('#progress')
 p.goto(base+'/aptitude')
 p.locator('input[value="1"]').first.check()
 p.click('#quiz .btn')
 assert p.inner_text('#quiz h2')=='1 / 20 correct'
 p.click('[type=reset]')
 assert p.locator('fieldset p:visible').count()==0
 p.goto(base+'/mock-tests?role=sp-l3')
 p.click('.start:visible')
 p.locator('textarea:visible').first.fill('hello')
 p.locator('[data-ready]:visible').first.check()
 p.reload()
 assert p.locator('textarea:visible').first.input_value()=='hello'
 p.click('.finish:visible')
 assert '1 / 4' in p.inner_text('output:visible')
 p.goto(base+'/portal',wait_until='commit')
 assert not errors,errors
 print(len(urls),'pages passed')
