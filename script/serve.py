#!/usr/bin/env python3
import http.server, socket, os, functools

PORT = 8000
DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def lan_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        return s.getsockname()[0]
    except Exception:
        return "localhost"
    finally:
        s.close()

class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

handler = functools.partial(H, directory=DIR)
print(f"Serving {DIR}\nOpen on your phone: http://{lan_ip()}:{PORT}")
http.server.ThreadingHTTPServer(("0.0.0.0", PORT), handler).serve_forever()
