import json
import random
from datetime import datetime, timedelta
import math

# Coordenadas base
COORDS = {
    "convenio1": {"lat": 20.74, "lng": -103.42, "nombre": "Convenio Principal"},
    "convenio2": {"lat": 20.6713, "lng": -103.3774, "nombre": "SEP"},
    "convenio3": {"lat": 20.686694, "lng": -103.326306, "nombre": "IMSS"},
    "financiera": {"lat": 20.6745, "lng": -103.3873, "id": 909},
    "vendedor_123": {"lat": 20.7062, "lng": -103.3639, "id": 123},
    "vendedor_79": {"lat": 20.6950, "lng": -103.3400, "id": 79},
    "cafeteria": {"lat": 20.681501410288686, "lng": -103.36643664227263}
}

# Límites de Guadalajara para distribución aleatoria
GUADALAJARA_BOUNDS = {
    "min_lat": 20.60,
    "max_lat": 20.75,
    "min_lng": -103.45,
    "max_lng": -103.30
}

def generar_punto_gaussiano(centro_lat, centro_lng, radio_km, concentracion_alta=True):
    """Genera un punto usando distribución gaussiana alrededor de un centro"""
    # Convertir km a grados (aproximación: 1 grado ≈ 111 km)
    radio_grados = radio_km / 111
    
    if concentracion_alta:
        # Distribución más concentrada (usar doble random para mayor concentración cerca del centro)
        angulo = random.uniform(0, 2 * math.pi)
        # Usar raíz cuadrada para concentrar más puntos cerca del centro
        distancia = random.random() * random.random() * radio_grados
    else:
        # Distribución más dispersa
        angulo = random.uniform(0, 2 * math.pi)
        distancia = random.uniform(0, radio_grados)
    
    # Calcular coordenadas
    lat = centro_lat + distancia * math.cos(angulo)
    lng = centro_lng + distancia * math.sin(angulo)
    
    return lat, lng

def generar_fecha_aleatoria():
    """Genera una fecha aleatoria en los últimos 6-12 meses"""
    fecha_fin = datetime.now()
    fecha_inicio = fecha_fin - timedelta(days=random.randint(180, 365))
    fecha_aleatoria = fecha_inicio + timedelta(days=random.randint(0, (fecha_fin - fecha_inicio).days))
    return fecha_aleatoria.strftime("%Y-%m-%dT%H:%M:%SZ")

def generar_id_solicitud(numero):
    """Genera un ID de solicitud"""
    return f"SOL{str(numero).zfill(3)}"

# Generar datos
firmas = []
contador_solicitud = 1

# 1. Distribución alrededor de convenios (concentración alta cerca del punto exacto)
# Convenio 1: ~25 puntos
for _ in range(25):
    lat, lng = generar_punto_gaussiano(COORDS["convenio1"]["lat"], COORDS["convenio1"]["lng"], 0.6, concentracion_alta=True)
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": random.choice([123, 79]),
        "id_convenio": "convenio1",
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.7, 1.0), 2)
    })
    contador_solicitud += 1

# Convenio 2: ~20 puntos
for _ in range(20):
    lat, lng = generar_punto_gaussiano(COORDS["convenio2"]["lat"], COORDS["convenio2"]["lng"], 0.6, concentracion_alta=True)
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": random.choice([123, 79]),
        "id_convenio": "convenio2",
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.7, 1.0), 2)
    })
    contador_solicitud += 1

# Convenio 3: ~18 puntos
for _ in range(18):
    lat, lng = generar_punto_gaussiano(COORDS["convenio3"]["lat"], COORDS["convenio3"]["lng"], 0.6, concentracion_alta=True)
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": random.choice([123, 79]),
        "id_convenio": "convenio3",
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.7, 1.0), 2)
    })
    contador_solicitud += 1

# 2. Concentración alta en oficinas financiera: ~12 puntos
for _ in range(12):
    lat, lng = generar_punto_gaussiano(COORDS["financiera"]["lat"], COORDS["financiera"]["lng"], 0.4, concentracion_alta=True)
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": random.choice([123, 79]),
        "id_convenio": random.choice(["convenio1", "convenio2", "convenio3"]),
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.8, 1.0), 2)
    })
    contador_solicitud += 1

# 3. 2-3 puntos en dirección del vendedor 123
for _ in range(3):
    lat, lng = generar_punto_gaussiano(COORDS["vendedor_123"]["lat"], COORDS["vendedor_123"]["lng"], 0.2, concentracion_alta=True)
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": 123,
        "id_convenio": random.choice(["convenio1", "convenio2", "convenio3"]),
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.6, 0.9), 2)
    })
    contador_solicitud += 1

# 4. 15 puntos en la cafetería/punto medio
for _ in range(15):
    lat, lng = generar_punto_gaussiano(COORDS["cafeteria"]["lat"], COORDS["cafeteria"]["lng"], 0.3, concentracion_alta=True)
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": random.choice([123, 79]),
        "id_convenio": random.choice(["convenio1", "convenio2", "convenio3"]),
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.6, 0.9), 2)
    })
    contador_solicitud += 1

# 5. 15 puntos distribuidos aleatoriamente por Guadalajara
for _ in range(15):
    lat = random.uniform(GUADALAJARA_BOUNDS["min_lat"], GUADALAJARA_BOUNDS["max_lat"])
    lng = random.uniform(GUADALAJARA_BOUNDS["min_lng"], GUADALAJARA_BOUNDS["max_lng"])
    firmas.append({
        "id_solicitud": generar_id_solicitud(contador_solicitud),
        "id_vendedor": random.choice([123, 79]),
        "id_convenio": random.choice(["convenio1", "convenio2", "convenio3"]),
        "id_direccion_financiera": 909,
        "lat": round(lat, 6),
        "lng": round(lng, 6),
        "fecha_firma": generar_fecha_aleatoria(),
        "intensidad": round(random.uniform(0.5, 0.8), 2)
    })
    contador_solicitud += 1

# Crear estructura completa del JSON
datos_completos = {
    "metadata": {
        "fecha_generacion": datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_puntos": len(firmas),
        "version": "1.0"
    },
    "puntos_referencia": {
        "convenios": [
            {
                "id": "convenio1",
                "nombre": COORDS["convenio1"]["nombre"],
                "lat": COORDS["convenio1"]["lat"],
                "lng": COORDS["convenio1"]["lng"],
                "tipo": "convenio"
            },
            {
                "id": "convenio2",
                "nombre": COORDS["convenio2"]["nombre"],
                "lat": COORDS["convenio2"]["lat"],
                "lng": COORDS["convenio2"]["lng"],
                "tipo": "convenio"
            },
            {
                "id": "convenio3",
                "nombre": COORDS["convenio3"]["nombre"],
                "lat": COORDS["convenio3"]["lat"],
                "lng": COORDS["convenio3"]["lng"],
                "tipo": "convenio"
            }
        ],
        "direcciones": [
            {
                "id": COORDS["financiera"]["id"],
                "nombre": "Dirección Financiera",
                "lat": COORDS["financiera"]["lat"],
                "lng": COORDS["financiera"]["lng"],
                "tipo": "financiera"
            },
            {
                "id": COORDS["vendedor_123"]["id"],
                "nombre": "Dirección Vendedor",
                "lat": COORDS["vendedor_123"]["lat"],
                "lng": COORDS["vendedor_123"]["lng"],
                "tipo": "vendedor"
            },
            {
                "id": COORDS["vendedor_79"]["id"],
                "nombre": "Dirección Vendedor",
                "lat": COORDS["vendedor_79"]["lat"],
                "lng": COORDS["vendedor_79"]["lng"],
                "tipo": "vendedor"
            }
        ]
    },
    "firmas": firmas
}

# Guardar en archivo JSON
with open('datos-geolocalizacion.json', 'w', encoding='utf-8') as f:
    json.dump(datos_completos, f, indent=2, ensure_ascii=False)

print(f"✅ Archivo 'datos-geolocalizacion.json' generado exitosamente")
print(f"📊 Total de puntos generados: {len(firmas)}")
print(f"📍 Distribución:")
print(f"   - Convenio 1: ~25 puntos")
print(f"   - Convenio 2: ~20 puntos")
print(f"   - Convenio 3: ~18 puntos")
print(f"   - Financiera: ~12 puntos")
print(f"   - Vendedor 123: 3 puntos")
print(f"   - Cafetería: 15 puntos")
print(f"   - Dispersos: 15 puntos")

