from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlparse
class Preview(SimpleHTTPRequestHandler):
    def do_GET(self):
        path=urlparse(self.path).path
        if path!='/' and '.' not in path:
            self.path=path+'.html'
        super().do_GET()
print('InfyTrack preview at http://127.0.0.1:8100/')
ThreadingHTTPServer(('127.0.0.1',8100),Preview).serve_forever()
