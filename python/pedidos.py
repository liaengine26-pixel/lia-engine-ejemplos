# LIA Engine · ejemplo: pedidos con stock y horario de entrega.
# La IA arma los pedidos; LIA comprueba cada registro antes de que lo uses.
#
#   pip install openai
#   export LIA_API_KEY=lia_...      (tu clave de LIA Engine: https://liaengine.com/consola)
#   export IA_API_KEY=sk-...        (la clave de tu IA)
#   python pedidos.py
import os
from openai import OpenAI, UnprocessableEntityError

cliente = OpenAI(
    base_url="https://liaengine.com/v1",
    api_key=os.environ["LIA_API_KEY"],
    default_headers={
        "x-lia-proveedor": "openai",
        "x-upstream-api-key": os.environ["IA_API_KEY"],
    },
)

pedidos = [
    {"producto": "yerba",  "cantidad": 6,  "stock": 10, "entrega": "09:30"},
    {"producto": "azúcar", "cantidad": 12, "stock": 8,  "entrega": "19:00"},
]

try:
    r = cliente.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Armá los pedidos de hoy. Devolveme un JSON con la lista items: producto, cantidad, stock y entrega (hh:mm)."}],
        extra_body={"lia": {"datos": pedidos, "clave": "producto", "reglas": [
            {"tipo": "cobertura"},                                                 # que no falte ningún pedido
            {"tipo": "campos", "campos": ["producto", "cantidad", "stock", "entrega"]},
            {"tipo": "comparar", "campo": "cantidad", "op": "<=", "otro": "stock"},  # no pedir más de lo que hay
            {"tipo": "rango", "campo": "entrega", "min": "08:00", "max": "18:00"},   # dentro del horario
        ]}},
    )
    lc = r.liaCertification
except UnprocessableEntityError as e:  # LIA responde 422 cuando no certifica
    lc = e.response.json()["liaCertification"]

print(lc["status"])  # CERTIFIED o UNRESOLVED
for regla in lc["reglas"]:
    print(regla["resultado"], regla["tipo"], regla.get("detalle", ""))
