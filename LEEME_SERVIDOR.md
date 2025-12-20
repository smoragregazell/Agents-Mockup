# Cómo usar el servidor local

## Problema
Si abres el archivo `mock.html` directamente desde el explorador (doble clic), el navegador bloqueará la carga del archivo JSON debido a restricciones de seguridad (CORS).

## Solución: Usar un servidor local

### Opción 1: Python (Recomendado)
Si tienes Python instalado:

```bash
python servidor_local.py
```

O si no funciona, usa:
```bash
python -m http.server 8000
```

Luego abre en tu navegador:
```
http://localhost:8000/mock.html
```

### Opción 2: Node.js
Si tienes Node.js instalado:

```bash
npx http-server -p 8000
```

Luego abre en tu navegador:
```
http://localhost:8000/mock.html
```

### Opción 3: Extensiones del navegador
- **Chrome/Edge**: Instala la extensión "Web Server for Chrome"
- **VS Code**: Usa la extensión "Live Server" (clic derecho en mock.html → "Open with Live Server")

### Opción 4: PHP
Si tienes PHP instalado:

```bash
php -S localhost:8000
```

Luego abre en tu navegador:
```
http://localhost:8000/mock.html
```

## Verificación
Una vez que uses el servidor local, deberías ver en la consola del navegador (F12):
- "Intentando cargar datos-geolocalizacion.json..."
- "Respuesta recibida: 200 OK"
- "Datos cargados correctamente"
- "Total de puntos cargados: 108"

