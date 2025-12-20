# Estructura de Datos para Mapa de Calor

## Instrucciones para Generación de Datos

**OBJETIVO**: Generar un archivo JSON llamado `datos-geolocalizacion.json` con datos ficticios de geolocalización de firmas para visualización en un mapa de calor.

**CANTIDAD**: Generar entre 500-800 puntos de firmas en el array `firmas`.

**DISTRIBUCIÓN DE PUNTOS**:
- Los puntos deben distribuirse alrededor de las coordenadas de referencia usando distribución gaussiana (más concentración cerca del centro, menos en los bordes)
- **Convenio 1 (20.74, -103.42)**: ~150-200 puntos, radio aproximado 0.5-0.8 km
- **Convenio 2/SEP (20.6713, -103.3774)**: ~120-150 puntos, radio aproximado 0.6-0.9 km
- **Convenio 3/IMSS (20.686694, -103.326306)**: ~100-130 puntos, radio aproximado 0.5-0.8 km
- **Financiera ID 909 (20.6745, -103.3873)**: ~80-120 puntos, radio aproximado 0.8-1.2 km
- **Vendedor ID 123 (20.7062, -103.3639)**: ~40-60 puntos dispersos
- **Vendedor ID 79 (20.6950, -103.3400)**: ~40-60 puntos dispersos
- **Punto medio/Cafetería (20.6806, -103.3568)**: ~30-50 puntos, radio pequeño 0.2-0.4 km
- Resto: puntos más dispersos en la zona general

**CAMPOS REQUERIDOS**:
- Cada punto debe tener `id_solicitud` único (formato sugerido: SOL001, SOL002, etc.)
- `id_vendedor`: alternar entre 123 y 79 de forma balanceada
- `id_convenio`: distribuir entre "convenio1", "convenio2", "convenio3" según la zona del punto
- `id_direccion_financiera`: siempre 909
- `lat` y `lng`: variar las coordenadas alrededor de los centros (usar variación de ±0.01 a ±0.05 grados aprox)
- `fecha_firma`: timestamps ISO variados en los últimos 6-12 meses
- `intensidad`: valor aleatorio entre 0.5 y 1.0

**IMPORTANTE**: Las coordenadas deben ser realistas dentro del área de Guadalajara, Jalisco. Mantener variaciones pequeñas para crear clusters visibles en el mapa de calor.

---

## Propuesta de Estructura JSON

### Archivo: `datos-geolocalizacion.json`

```json
{
  "metadata": {
    "fecha_generacion": "2024-09-02T10:16:00Z",
    "total_puntos": 500,
    "version": "1.0"
  },
  "puntos_referencia": {
    "convenios": [
      {
        "id": "convenio1",
        "nombre": "Convenio Principal",
        "lat": 20.74,
        "lng": -103.42,
        "tipo": "convenio"
      },
      {
        "id": "convenio2",
        "nombre": "SEP",
        "lat": 20.6713,
        "lng": -103.3774,
        "tipo": "convenio"
      },
      {
        "id": "convenio3",
        "nombre": "IMSS",
        "lat": 20.686694,
        "lng": -103.326306,
        "tipo": "convenio"
      }
    ],
    "direcciones": [
      {
        "id": 909,
        "nombre": "Dirección Financiera",
        "lat": 20.6745,
        "lng": -103.3873,
        "tipo": "financiera"
      },
      {
        "id": 123,
        "nombre": "Dirección Vendedor",
        "lat": 20.7062,
        "lng": -103.3639,
        "tipo": "vendedor"
      },
      {
        "id": 79,
        "nombre": "Dirección Vendedor",
        "lat": 20.6950,
        "lng": -103.3400,
        "tipo": "vendedor"
      }
    ]
  },
  "firmas": [
    {
      "id_solicitud": "SOL001",
      "id_vendedor": 123,
      "id_convenio": "convenio1",
      "id_direccion_financiera": 909,
      "lat": 20.7401,
      "lng": -103.4201,
      "fecha_firma": "2024-08-15T14:30:00Z",
      "intensidad": 0.85
    },
    {
      "id_solicitud": "SOL002",
      "id_vendedor": 79,
      "id_convenio": "convenio2",
      "id_direccion_financiera": 909,
      "lat": 20.6714,
      "lng": -103.3775,
      "fecha_firma": "2024-08-16T10:15:00Z",
      "intensidad": 0.92
    }
  ]
}
```

## Descripción de Campos

### `metadata`
- **fecha_generacion**: Timestamp ISO de cuando se generaron los datos
- **total_puntos**: Número total de firmas en el array `firmas`
- **version**: Versión del formato de datos

### `puntos_referencia`
Contiene los puntos fijos del mapa que se mostrarán como marcadores.

#### `convenios[]`
- **id**: Identificador único del convenio (convenio1, convenio2, convenio3)
- **nombre**: Nombre descriptivo del convenio
- **lat**: Latitud (número decimal)
- **lng**: Longitud (número decimal)
- **tipo**: Siempre "convenio"

#### `direcciones[]`
- **id**: ID numérico único de la dirección (909 = financiera, 123 y 79 = vendedores)
- **nombre**: Nombre descriptivo
- **lat**: Latitud (número decimal)
- **lng**: Longitud (número decimal)
- **tipo**: "financiera" o "vendedor"

### `firmas[]`
Array con todos los puntos de firmas que generarán el mapa de calor.

- **id_solicitud**: ID único de la solicitud/operación
- **id_vendedor**: ID del vendedor (123 o 79)
- **id_convenio**: ID del convenio al que pertenece ("convenio1", "convenio2", "convenio3")
- **id_direccion_financiera**: ID de la dirección financiera (normalmente 909)
- **lat**: Latitud donde se firmó (número decimal)
- **lng**: Longitud donde se firmó (número decimal)
- **fecha_firma**: Timestamp ISO de cuando se realizó la firma
- **intensidad**: Valor entre 0.0 y 1.0 para la intensidad del punto en el heatmap (opcional, puede calcularse automáticamente)

## Funcionalidades que se Implementarán

1. **Hover sobre zonas de densidad**: Mostrar conteo de puntos en área visible/zoom
2. **Filtros**:
   - Por `id_vendedor` (123 o 79)
   - Por `id_convenio` (convenio1, convenio2, convenio3)
   - Por `id_direccion_financiera` (909)
   - Por estado (Jalisco)
   - Por persona (si se agrega ese campo)

3. **Marcadores fijos**: Mostrar puntos de referencia con etiquetas:
   - Convenios con su nombre
   - Dirección Financiera (ID 909)
   - Direcciones Vendedor (ID 123 y 79)

## Notas para Generación de Datos

- **Convenio 1**: Coordenadas exactas: 20.74°N, -103.42°O
- **Convenio 2 (SEP)**: Coordenadas exactas: 20.6713, -103.3774
- **Convenio 3 (IMSS)**: Coordenadas: 20.686694, -103.326306 (ya existente)
- **Financiera (ID 909)**: Coordenadas: 20.6745, -103.3873
- **Vendedor (ID 123)**: Coordenadas: 20.7062, -103.3639
- **Vendedor (ID 79)**: Coordenadas propuestas: 20.6950, -103.3400 (inventada, pero cercana a la zona)

## Distribución Sugerida de Puntos

Los puntos deben estar distribuidos alrededor de:
- Convenios (concentración mayor cerca del convenio)
- Dirección financiera (cluster importante)
- Direcciones de vendedores (dispersión moderada)
- Cafetería/punto medio entre convenio y financiera (pequeño cluster)

El archivo debe contener cientos de puntos (ej: 300-800) para que el mapa de calor sea significativo.

