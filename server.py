from http.server import HTTPServer, SimpleHTTPRequestHandler
import ssl
import json


class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        response = {"message": "Conexão segura estabelecida via HTTPS!"}
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode())


# Configurar servidor HTTP normal
server_address = ("127.0.0.1", 4443)
httpd = HTTPServer(server_address, Handler)

# Criar contexto SSL moderno (Python 3.10+)
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")

# Envelopar o socket com TLS moderno
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print("Servidor HTTPS rodando em https://localhost:4443")
httpd.serve_forever()
