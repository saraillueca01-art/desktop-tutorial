/**
 * Clase gratis de Pilates · Recogida de contactos de la landing (pilates-clase-gratis/index.html)
 *
 * Pégalo en Extensiones > Apps Script de la hoja de cálculo donde quieras guardar los contactos.
 * Cada vez que alguien se apunta, añade una fila en la pestaña "Leads". No envía ningún email.
 *
 * Instrucciones de instalación en pilates-clase-gratis/CONECTAR.md
 */

// Hoja "Leads Clase Gratis Pilates" del Drive de saraillueca01@gmail.com
const NOMBRE_HOJA = 'Leads';

// [nombre del campo en el formulario, título de la columna]
const CAMPOS = [
  ['nombre', 'Nombre'],
  ['telefono', 'Teléfono'],
  ['email', 'Email'],
  ['horario', 'Horario preferido'],
  ['novedades', 'Acepta promociones'],
  ['origen', 'Origen'],
];

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.web) return respuesta_(); // campo trampa antispam relleno: se ignora

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const hoja = obtenerHoja_();
    const valores = CAMPOS.map(([campo]) => limpiar_(p[campo]) || (campo === 'novedades' ? 'No' : ''));
    hoja.appendRow([new Date()].concat(valores, ['Nuevo']));
  } finally {
    lock.releaseLock();
  }

  return respuesta_();
}

// Para comprobar que la URL funciona abriéndola en el navegador
function doGet() {
  return ContentService.createTextOutput('El formulario de la clase gratis de Pilates está conectado.');
}

function obtenerHoja_() {
  const libro = SpreadsheetApp.getActiveSpreadsheet();
  let hoja = libro.getSheetByName(NOMBRE_HOJA);
  if (!hoja) {
    hoja = libro.getSheets()[0];
    hoja.setName(NOMBRE_HOJA);
  }
  if (hoja.getLastRow() === 0) {
    const titulos = ['Fecha'].concat(CAMPOS.map(([, titulo]) => titulo), ['Estado']);
    hoja.appendRow(titulos);
    hoja.setFrozenRows(1);
    hoja.getRange(1, 1, 1, titulos.length).setFontWeight('bold').setBackground('#4f8a76').setFontColor('#ffffff');
  }
  return hoja;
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
