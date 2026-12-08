/**
 * Clase gratis de Pilates · Contactos de la landing (pilates-clase-gratis/index.html)
 *
 * Pégalo en Extensiones > Apps Script de la hoja "Leads Clase Gratis Pilates" e implementa como aplicación web.
 * Cada vez que alguien rellena el formulario, añade una fila. La columna "Pack contratado" la rellena recepción.
 */

const TITULOS = ['Fecha', 'Nombre', 'Teléfono', 'Email', 'Horario preferido', 'Acepta promociones', 'Origen', 'Pack contratado'];
const CAMPOS = ['nombre', 'telefono', 'email', 'horario', 'novedades', 'origen'];

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.web) return respuesta_(); // campo trampa antispam relleno: se ignora

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const hoja = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    hoja.getRange(1, 1, 1, TITULOS.length).setValues([TITULOS]).setFontWeight('bold');
    const valores = CAMPOS.map(c => limpiar_(p[c]) || (c === 'novedades' ? 'No' : ''));
    hoja.appendRow([new Date()].concat(valores));
  } finally {
    lock.releaseLock();
  }
  return respuesta_();
}

// Para comprobar que la URL funciona abriéndola en el navegador
function doGet() {
  return ContentService.createTextOutput('El formulario de la clase gratis de Pilates está conectado.');
}

function limpiar_(v) {
  let s = (v || '').toString().trim().slice(0, 1000);
  // Evita que un texto que empiece por = + - @ se interprete como fórmula en la hoja
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}

function respuesta_() {
  return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
}
