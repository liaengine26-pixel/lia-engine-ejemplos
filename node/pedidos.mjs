// LIA Engine · ejemplo: pedidos con stock y horario de entrega (Node 18 o superior, sin dependencias).
// La IA arma los pedidos; LIA comprueba cada registro antes de que lo uses.
//
//   LIA_API_KEY=lia_... IA_API_KEY=sk-... node pedidos.mjs
const pedidos = [
  { producto: 'yerba', cantidad: 6, stock: 10, entrega: '09:30' },
  { producto: 'azúcar', cantidad: 12, stock: 8, entrega: '19:00' }
];

const r = await fetch('https://liaengine.com/v1/chat/completions', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${process.env.LIA_API_KEY}`,
    'x-lia-proveedor': 'openai',
    'x-upstream-api-key': process.env.IA_API_KEY
  },
  body: JSON.stringify({
    model: 'gpt-4o-mini',
    messages: [{ role: 'user', content: 'Armá los pedidos de hoy. Devolveme un JSON con la lista items: producto, cantidad, stock y entrega (hh:mm).' }],
    lia: {
      datos: pedidos,
      clave: 'producto',
      reglas: [
        { tipo: 'cobertura' },                                                  // que no falte ningún pedido
        { tipo: 'campos', campos: ['producto', 'cantidad', 'stock', 'entrega'] },
        { tipo: 'comparar', campo: 'cantidad', op: '<=', otro: 'stock' },       // no pedir más de lo que hay
        { tipo: 'rango', campo: 'entrega', min: '08:00', max: '18:00' }         // dentro del horario
      ]
    }
  })
});

// 200 = certificada, 422 = no certificada. En los dos casos viene liaCertification.
const { liaCertification: lc, error } = await r.json();
if (!lc) throw new Error(`HTTP ${r.status}: ${error}`);
console.log(lc.status); // CERTIFIED o UNRESOLVED
for (const regla of lc.reglas) console.log(regla.resultado, regla.tipo, regla.detalle || '');
