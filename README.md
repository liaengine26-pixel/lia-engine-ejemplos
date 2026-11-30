# LIA Engine · ejemplos

Ejemplos para comprobar por código cada respuesta de tu IA **antes** de usarla.

LIA Engine se pone entre tu código y tu IA, con la misma API de OpenAI. Vos declarás las reglas en el mismo pedido; LIA las comprueba en cada registro de la respuesta. Si cumple, la respuesta vuelve con un certificado firmado. Si no, no se certifica y te dice qué registro falló.

Seguís usando tu IA y tu propia clave.

## El ejemplo: pedidos con stock y horario

Dos pedidos. El segundo pide más de lo que hay en stock y se entrega fuera del horario.

```python
extra_body={"lia": {"datos": pedidos, "clave": "producto", "reglas": [
    {"tipo": "cobertura"},                                                 # que no falte ningún pedido
    {"tipo": "campos", "campos": ["producto", "cantidad", "stock", "entrega"]},
    {"tipo": "comparar", "campo": "cantidad", "op": "<=", "otro": "stock"},  # no pedir más de lo que hay
    {"tipo": "rango", "campo": "entrega", "min": "08:00", "max": "18:00"},   # dentro del horario
]}}
```

Lo que devuelve:

```
UNRESOLVED
CUMPLE VALID_JSON_STRUCTURE
CUMPLE REQUIRED_FIELDS
NO_CUMPLE COMPARAR_CAMPOS "cantidad" <= "stock": #2 cantidad = 12, stock = 8
NO_CUMPLE RANGO "entrega" debe estar entre 08:00 y 18:00: #2 entrega = 19:00
CUMPLE COBERTURA_CLAVES
CUMPLE VINCULO_CLAVE
```

### Por qué van los datos

Cuando la IA ve que un pedido no cumple una regla, a veces lo saca de la respuesta sin avisar. Con tus registros en `lia.datos` y la regla `cobertura`, LIA comprueba que estén todos y que ningún valor haya cambiado. Si falta uno, tampoco se certifica.

## Correrlo

Necesitás una clave de LIA Engine (50 verificaciones gratis, sin tarjeta: [liaengine.com/consola](https://liaengine.com/consola)) y la clave de tu IA.

| Lenguaje | Archivo | Cómo |
|---|---|---|
| Python | [`python/pedidos.py`](python/pedidos.py) | `pip install openai` y `python pedidos.py` |
| Node 18+ | [`node/pedidos.mjs`](node/pedidos.mjs) | `node pedidos.mjs` |
| curl | [`curl/pedidos.sh`](curl/pedidos.sh) | `sh pedidos.sh` |
| Postman, Insomnia, Bruno | [`clientes-api/LIA-Engine.postman_collection.json`](clientes-api/LIA-Engine.postman_collection.json) | Importá la colección y completá `lia_api_key` e `ia_api_key` |
| VS Code o JetBrains | [`clientes-api/pedidos.http`](clientes-api/pedidos.http) | Abrilo y tocá «Send Request» |

¿Usás otro cliente de API? Casi todos importan comandos curl: pegá el de [`curl/pedidos.sh`](curl/pedidos.sh).

Las claves van en variables de entorno: `LIA_API_KEY` (la de LIA Engine) e `IA_API_KEY` (la de tu IA). No las pongas en el código.

LIA responde **200** cuando certifica y **422** cuando no. En los dos casos el cuerpo trae `liaCertification` con el estado y el resultado de cada regla. En Python, la librería de OpenAI convierte el 422 en `UnprocessableEntityError`: el ejemplo lo atrapa.

## Reglas que podés declarar hoy

| Tipo | Para qué |
|---|---|
| `campos`, `cantidad`, `orden`, `permitidos`, `json` | La forma de la respuesta |
| `rango` | Cada registro dentro de un rango de números, fechas (`aaaa-mm-dd`) u horas (`hh:mm`): turnos, vencimientos, límites |
| `comparar` | Un campo contra otro del mismo registro: cantidad contra stock, fin después del inicio |
| `filtro`, `ranking`, `cobertura`, `total`, `promedio`, `maximo`, `minimo` | Contra tus datos, enviados en `lia.datos` |

Además, sin declarar nada, LIA comprueba facturas (IVA, percepciones y total), cruces de tablas, diagramas y fotos de comprobantes. Si tu proceso necesita una regla nueva, la sumamos.

## Certificados

Cada respuesta certificada sale con un certificado firmado con Ed25519. Cualquiera lo puede comprobar con el [verificador público](https://liaengine.com/verificar_certificado.js), sin cuenta.

## Más

- Guía para desarrolladores: [liaengine.com/validar-ia-desarrolladores](https://liaengine.com/validar-ia-desarrolladores)
- English: [liaengine.com/en/ai-output-validation-developers](https://liaengine.com/en/ai-output-validation-developers)

---

**English, in short:** LIA Engine sits between your code and your AI (OpenAI-compatible API) and checks every record of each response against the rules you declare in the same request. Passing answers come back with a signed certificate; failing ones are not certified and say which record failed. Run the examples above with `LIA_API_KEY` and `IA_API_KEY` set. Rule and field names are in Spanish.

Licencia: MIT.
