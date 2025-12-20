# Propuesta: Estructura de Créditos Marcados como Fraude

## Análisis de Puntos Sospechosos

Después de analizar los datos geográficos, he identificado patrones que podrían indicar fraude:

### Puntos sospechosos identificados:

1. **SOL094** (20.622984, -103.417568): ~7km al sur del Convenio Principal - distancia excesiva
2. **SOL098** (20.72769, -103.348531): ~12km al norte, muy alejado de todos los convenios
3. **SOL099** (20.734683, -103.353862): También muy al norte, lejos de convenios
4. **SOL100** (20.719313, -103.307577): ~13km al este-noreste, extremadamente lejos
5. **SOL076** (20.706213, -103.363809): Firma en dirección del vendedor, pero debería estar cerca del convenio

## Propuesta de Estructura JSON

Se propone agregar una nueva sección `creditos_fraude` al JSON con la siguiente estructura:

```json
{
  "metadata": { ... },
  "puntos_referencia": { ... },
  "firmas": [ ... ],
  "creditos_fraude": [
    {
      "id_credito": "CRED001",
      "id_solicitud": "SOL094",
      "id_persona": "PER094",
      "id_vendedor": 79,
      "id_convenio": "convenio1",
      "fecha_deteccion": "2025-07-15T10:30:00Z",
      "razon": "Firma realizada a 7.2 km del convenio esperado (Convenio Principal). Distancia excede significativamente el umbral permitido de 500 metros. Ubicación sospechosa: zona sur de Guadalajara sin relación aparente con puntos de operación.",
      "coordenadas_firma": {
        "lat": 20.622984,
        "lng": -103.417568
      },
      "distancia_convenio_metros": 7200,
      "severidad": "alta"
    },
    {
      "id_credito": "CRED002",
      "id_solicitud": "SOL098",
      "id_persona": "PER098",
      "id_vendedor": 123,
      "id_convenio": "convenio1",
      "fecha_deteccion": "2025-11-05T14:20:00Z",
      "razon": "Firma realizada a 11.8 km del convenio esperado. Ubicación en zona norte de Guadalajara completamente alejada de todos los puntos de referencia (convenios, financiera, vendedores). Patrón geográfico inconsistente con operaciones normales.",
      "coordenadas_firma": {
        "lat": 20.72769,
        "lng": -103.348531
      },
      "distancia_convenio_metros": 11800,
      "severidad": "alta"
    },
    {
      "id_credito": "CRED003",
      "id_solicitud": "SOL099",
      "id_persona": "PER099",
      "id_vendedor": 123,
      "id_convenio": "convenio1",
      "fecha_deteccion": "2025-06-12T09:15:00Z",
      "razon": "Firma a 10.5 km del convenio. Coordenadas extremadamente alejadas del área de operación esperada. Mismo patrón que CRED002, sugiriendo posible red de fraude coordinado.",
      "coordenadas_firma": {
        "lat": 20.734683,
        "lng": -103.353862
      },
      "distancia_convenio_metros": 10500,
      "severidad": "alta"
    },
    {
      "id_credito": "CRED004",
      "id_solicitud": "SOL100",
      "id_persona": "PER100",
      "id_vendedor": 123,
      "id_convenio": "convenio2",
      "fecha_deteccion": "2025-07-20T16:45:00Z",
      "razon": "Firma realizada a 13.2 km del convenio SEP esperado, dirección este-noreste. Ubicación completamente fuera del área metropolitana de operación. Distancia excesiva indica posible falsificación de geolocalización o suplantación de identidad.",
      "coordenadas_firma": {
        "lat": 20.719313,
        "lng": -103.307577
      },
      "distancia_convenio_metros": 13200,
      "severidad": "crítica"
    },
    {
      "id_credito": "CRED005",
      "id_solicitud": "SOL076",
      "id_persona": "PER076",
      "id_vendedor": 123,
      "id_convenio": "convenio2",
      "fecha_deteccion": "2025-06-12T11:30:00Z",
      "razon": "Firma realizada exactamente en la dirección del vendedor (ID 123) en lugar del convenio esperado (SEP). Aunque la distancia es menor (3.8 km), el patrón indica posible operación fuera de protocolo o suplantación. Múltiples firmas en esta ubicación sugieren patrón sistemático.",
      "coordenadas_firma": {
        "lat": 20.706213,
        "lng": -103.363809
      },
      "distancia_convenio_metros": 3800,
      "severidad": "media"
    }
  ]
}
```

## Descripción de Campos

### `creditos_fraude[]`
Array con créditos marcados como fraude confirmado.

- **id_credito**: ID único del crédito (CRED001, CRED002, etc.)
- **id_solicitud**: ID de la solicitud que corresponde (debe coincidir con una entrada en `firmas`)
- **id_persona**: ID de la persona/solicitante
- **id_vendedor**: ID del vendedor asociado
- **id_convenio**: Convenio al que debería pertenecer
- **fecha_deteccion**: Timestamp ISO de cuando se detectó/marcó como fraude
- **razon**: Descripción detallada del motivo del fraude (en lenguaje natural)
- **coordenadas_firma**: Latitud y longitud donde se realizó la firma
- **distancia_convenio_metros**: Distancia en metros desde la firma hasta el convenio esperado
- **severidad**: Nivel de severidad ("baja", "media", "alta", "crítica")

## Criterios de Fraude Considerados

1. **Distancia excesiva del convenio**: Firmas a más de 3-5 km del convenio esperado
2. **Ubicaciones anómalas**: Puntos completamente alejados de todas las referencias
3. **Patrones inconsistentes**: Firmas en ubicaciones del vendedor cuando deberían ser en convenio
4. **Clusters sospechosos**: Múltiples firmas en ubicaciones inusuales similares

## Notas de Implementación

- Esta estructura permite vincular fácilmente con las `firmas` existentes usando `id_solicitud`
- Se puede usar para filtrar/visualizar créditos fraudulentos en el mapa
- Los campos `distancia_convenio_metros` y `severidad` facilitan análisis y reportes
- La `razon` en lenguaje natural permite explicación clara para revisores humanos

