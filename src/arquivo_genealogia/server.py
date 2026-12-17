import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import archive, demo
from .web import PAGINA

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/api/health":
            self._send(200,json.dumps({"ok":True,"agente":"ara1382","porta":13820}),"application/json")
        elif self.path=="/api/demo":
            self._send(200,json.dumps(demo(),ensure_ascii=False),"application/json")
        else:
            self._send(200,PAGINA,"text/html; charset=utf-8")
    def do_POST(self):
        if self.path!="/api/archive":
            self._send(404,"{}","application/json"); return
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))))
            self._send(200,json.dumps(archive(data),ensure_ascii=False),"application/json")
        except Exception as e:
            self._send(400,json.dumps({"error":str(e)}),"application/json")

def serve():
    print("ARA 1382 at http://127.0.0.1:13820")
    HTTPServer(("127.0.0.1",13820),Handler).serve_forever()
