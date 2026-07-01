from http.server import BaseHTTPRequestHandler, HTTPServer

class MonServeur(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/hello":
            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Bonjour !")
        else:
            self.send_response(404)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(b"Page non trouvee")

serveur = HTTPServer(("localhost", 8000), MonServeur)

print("Serveur lance sur http://localhost:8000")
serveur.serve_forever()