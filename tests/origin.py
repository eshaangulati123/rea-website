"""Clone a small site served on loopback, for tests."""
import http.server
import mimetypes
import threading

from perfectclone.mirror import mirror

APP, CHUNK_JS = "/a/app.js", "/a/app.js/chunk.js"


def file_and_folder(first, app=b"", chunk=b""):
    """A site where /a/app.js is a file and also the folder of /a/app.js/chunk.js. first imports
    the other one, so first always downloads first."""
    bodies = {"/": b"<html></html>", APP: app, CHUNK_JS: chunk}
    bodies[first] += f'import("{CHUNK_JS if first == APP else APP}");'.encode()
    return bodies


def clone(out, bodies, assets):
    """Mirror a loopback site serving bodies ({path: bytes}) into out, starting from assets.
    Returns mirror()'s failures."""
    return mirror_site(out, bodies, assets)[2]


def mirror_site(out, bodies, assets, **options):
    """clone(), passing options on to mirror() and returning everything it returns."""

    class Site(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200 if self.path in bodies else 404)
            kind = "text/html" if self.path == "/" else mimetypes.guess_type(self.path)[0]
            self.send_header("Content-Type", kind or "application/octet-stream")
            self.end_headers()
            self.wfile.write(bodies.get(self.path, b""))

        def log_message(self, *args):
            pass

    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Site)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}"
    try:
        return mirror([{"url": base + "/"}], [base + a for a in assets], out, log=lambda *_: None,
                      **options)
    finally:
        httpd.shutdown()
