#!/bin/sh
# LIA Engine · ejemplo con curl: pedidos con stock y horario de entrega.
#   LIA_API_KEY=lia_... IA_API_KEY=sk-... sh pedidos.sh
curl -s https://liaengine.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $LIA_API_KEY" \
  -H "x-lia-proveedor: openai" \
  -H "x-upstream-api-key: $IA_API_KEY" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [{"role": "user", "content": "Armá los pedidos de hoy. Devolveme un JSON con la lista items: producto, cantidad, stock y entrega (hh:mm)."}],
    "lia": {
      "datos": [
        {"producto": "yerba",  "cantidad": 6,  "stock": 10, "entrega": "09:30"},
        {"producto": "azúcar", "cantidad": 12, "stock": 8,  "entrega": "19:00"}
      ],
      "clave": "producto",
      "reglas": [
        {"tipo": "cobertura"},
        {"tipo": "campos", "campos": ["producto", "cantidad", "stock", "entrega"]},
        {"tipo": "comparar", "campo": "cantidad", "op": "<=", "otro": "stock"},
        {"tipo": "rango", "campo": "entrega", "min": "08:00", "max": "18:00"}
      ]
    }
  }'
