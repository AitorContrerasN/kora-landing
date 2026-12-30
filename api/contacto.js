// Recibe el formulario de la web y lo manda por correo al Gmail de Kora.
// No guarda nada. Documentación: docs/formulario.md
const nodemailer = require('nodemailer');

const BUZON = 'kora.oposiciones@gmail.com';
// Campo del formulario y longitud máxima. Lo que no esté aquí se ignora.
const CAMPOS = { Nombre: 100, email: 254, Teléfono: 30, Situación: 60, Mensaje: 2000, 'Interés en modalidad online': 2 };

const mismoSitio = (req) => {
  try { return new URL(req.headers.origin).host === req.headers.host; } catch { return false; }
};

module.exports = async (req, res) => {
  const responder = (estado, success) => res.status(estado).json({ success });
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return responder(405, false); }
  if (!mismoSitio(req)) return responder(403, false);

  let cuerpo;
  try { cuerpo = req.body; } catch { return responder(400, false); } // JSON mal formado
  if (!cuerpo || typeof cuerpo !== 'object') return responder(400, false);
  // Casilla oculta: solo la marcan los robots. Se les dice que sí y no se envía nada.
  if (cuerpo.botcheck) return responder(200, true);

  const d = {};
  for (const [campo, max] of Object.entries(CAMPOS)) {
    const v = cuerpo[campo] === undefined ? '' : cuerpo[campo];
    if (typeof v !== 'string' || v.length > max) return responder(400, false);
    d[campo] = v.replace(/\s+/g, ' ').trim();
  }
  if (!d.Nombre || !/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(d.email) || cuerpo['Acepta la política de privacidad'] !== 'Sí') return responder(400, false);

  if (!process.env.GMAIL_APP_PASSWORD) {
    console.error('contacto: falta GMAIL_APP_PASSWORD en Vercel');
    return responder(500, false);
  }
  try {
    await nodemailer.createTransport({
      service: 'gmail',
      auth: { user: BUZON, pass: process.env.GMAIL_APP_PASSWORD.replace(/\s/g, '') },
      connectionTimeout: 8000, greetingTimeout: 8000, socketTimeout: 10000,
    }).sendMail({
      from: { name: 'Web de Kora', address: BUZON },
      to: BUZON,
      replyTo: { name: d.Nombre, address: d.email },
      subject: 'Nuevo mensaje desde la web de Kora',
      text: Object.keys(CAMPOS).filter((c) => d[c]).map((c) => `${c === 'email' ? 'Email' : c}: ${d[c]}`).join('\n')
        + '\n\nHa aceptado la política de privacidad. Si respondes a este correo, le llega a esta persona.',
    });
    console.log('contacto: enviado');
    return responder(200, true);
  } catch (e) {
    // Solo el código: el mensaje de error podría llevar datos de la persona.
    console.error('contacto: Gmail no ha aceptado el envío', e.code || '', e.responseCode || '');
    return responder(502, false);
  }
};
