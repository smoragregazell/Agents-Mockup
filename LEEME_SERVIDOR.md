# Cómo usar el servidor local

## Problema
Si abres el archivo `mock.html` directamente desde el explorador (doble clic), el navegador bloqueará la carga del archivo JSON debido a restricciones de seguridad (CORS).

## Solución: Usar un servidor local

### Opción 1: Python (Recomendado)
Si tienes Python instalado:

```bash
python servidor_local.py
```

El servidor usará el puerto **8080** por defecto. Si ese puerto también está ocupado, intentará automáticamente con 8081, 8082, etc.

**Para especificar un puerto manualmente:**
```bash
python servidor_local.py 9000
```

O si prefieres usar el módulo http.server directamente:
```bash
python -m http.server 8080
```

Luego abre en tu navegador:
```
http://localhost:8080/mock.html
```

### Opción 2: Node.js
Si tienes Node.js instalado:

```bash
npx http-server -p 8080
```

Luego abre en tu navegador:
```
http://localhost:8080/mock.html
```

### Opción 3: Extensiones del navegador
- **Chrome/Edge**: Instala la extensión "Web Server for Chrome"
- **VS Code**: Usa la extensión "Live Server" (clic derecho en mock.html → "Open with Live Server")

### Opción 4: PHP
Si tienes PHP instalado:

```bash
php -S localhost:8080
```

Luego abre en tu navegador:
```
http://localhost:8080/mock.html
```

## Verificación
Una vez que uses el servidor local, deberías ver en la consola del navegador (F12):
- "Intentando cargar datos-geolocalizacion.json..."
- "Respuesta recibida: 200 OK"
- "Datos cargados correctamente"
- "Total de puntos cargados: 108"

