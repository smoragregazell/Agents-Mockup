#!/usr/bin/env python3
"""
Servidor HTTP simple para servir los archivos HTML y JSON localmente
Uso: python servidor_local.py [puerto]
Ejemplo: python servidor_local.py 8080
"""

import http.server
import socketserver
import os
import sys

# Puerto por defecto (8080 si no se especifica)
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8080

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Agregar headers CORS para permitir carga de archivos locales
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def log_message(self, format, *args):
        # Reducir verbosidad de los logs
        pass

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Intentar iniciar el servidor, si el puerto está ocupado, probar con otro
    puerto_actual = PORT
    max_intentos = 5
    
    for intento in range(max_intentos):
        try:
            with socketserver.TCPServer(("", puerto_actual), MyHTTPRequestHandler) as httpd:
                print(f"🚀 Servidor iniciado en http://localhost:{puerto_actual}")
                print(f"📂 Abre tu navegador en: http://localhost:{puerto_actual}/mock.html")
                print(f"📊 Estadísticas avanzadas: http://localhost:{puerto_actual}/estadisticas-avanzadas.html")
                print(f"⏹️  Presiona Ctrl+C para detener el servidor\n")
                try:
                    httpd.serve_forever()
                except KeyboardInterrupt:
                    print("\n🛑 Servidor detenido")
                break
        except OSError as e:
            if e.errno == 98 or "Address already in use" in str(e):
                if intento < max_intentos - 1:
                    puerto_actual += 1
                    print(f"⚠️  Puerto {puerto_actual - 1} ocupado, intentando con puerto {puerto_actual}...")
                else:
                    print(f"❌ No se pudo encontrar un puerto disponible después de {max_intentos} intentos")
                    print(f"💡 Intenta especificar un puerto manualmente: python servidor_local.py 9000")
                    sys.exit(1)
            else:
                raise

