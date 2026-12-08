/**
 * Clase gratis de Pilates · Contactos de la landing (pilates-clase-gratis/index.html)
 *
 * Pégalo en Extensiones > Apps Script de la hoja "Leads Clase Gratis Pilates".
 * - doPost: cada vez que alguien rellena el formulario, añade una fila en "Leads".
 * - prepararHoja: ejecútalo una vez (botón ▶) para crear las columnas de seguimiento,
 *   los desplegables, los colores y la pestaña "Resumen".
 * - onEdit: al rellenar el seguimiento, la columna Estado se actualiza sola.
 *
 * Instrucciones de instalación en pilates-clase-gratis/CONECTAR.md
 */

const NOMBRE_HOJA = 'Leads';
const NOMBRE_RESUMEN = 'Resumen';
const FILAS = 1000;

// [nombre del campo en el formulario, título de la columna]
const CAMPOS = [
  ['nombre', 'Nombre'],
  ['telefono', 'Teléfono'],
  ['email', 'Email'],
  ['horario', 'Horario preferido'],
  ['novedades', 'Acepta promociones'],
  ['origen', 'Origen'],
];

// Columnas que rellena recepción. [título, opciones del desplegable o 'fecha' o null]
const ESTADOS = ['Nuevo', 'Contactado', 'No contesta', 'Clase reservada', 'Clase hecha', 'Ha cogido bono', 'No interesado'];
const SEGUIMIENTO = [
  ['Estado', ESTADOS],
  ['¿Ha contestado?', ['Sí', 'No contesta', 'Volver a llamar', 'Número erróneo']],
  ['Fecha de contacto', 'fecha'],
  ['Fecha clase gratis', 'fecha'],
  ['¿Vino a la clase?', ['Sí', 'No vino', 'Cancelada']],
  ['¿Ha cogido bono?', ['Sí', 'No', 'Lo está pensando']],
  ['Bono contratado', null],
  ['Atendido por', null],
  ['Notas', null],
];

const TITULOS = ['Fecha solicitud'].concat(CAMPOS.map(([, t]) => t), SEGUIMIENTO.map(([t]) => t));
const col = titulo => TITULOS.indexOf(titulo) + 1;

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

// Ejecutar una vez desde el editor de Apps Script
function prepararHoja() {
  const libro = SpreadsheetApp.getActiveSpreadsheet();
  const hoja = obtenerHoja_();
  const n = TITULOS.length;

  hoja.getRange(1, 1, 1, n).setValues([TITULOS])
    .setFontWeight('bold').setFontColor('#ffffff').setBackground('#4f8a76')
    .setVerticalAlignment('middle').setWrap(true);
  hoja.setRowHeight(1, 42);
  hoja.setFrozenRows(1);
  hoja.setFrozenColumns(2);
  hoja.getRange(1, col('Estado'), 1, SEGUIMIENTO.length).setBackground('#b8955a');

  // Desplegables y fechas
  SEGUIMIENTO.forEach(([titulo, tipo]) => {
    const rango = hoja.getRange(2, col(titulo), FILAS - 1, 1);
    if (Array.isArray(tipo)) {
      rango.setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(tipo, true).setAllowInvalid(false).build());
    } else if (tipo === 'fecha') {
      rango.setDataValidation(SpreadsheetApp.newDataValidation().requireDate().setAllowInvalid(false).build());
      rango.setNumberFormat('dd/mm/yyyy');
    }
  });
  hoja.getRange(2, 1, FILAS - 1, 1).setNumberFormat('dd/mm/yyyy hh:mm');
  hoja.getRange(2, col('Teléfono'), FILAS - 1, 1).setNumberFormat('@');

  // Colores por fila según el estado
  const datos = hoja.getRange(2, 1, FILAS - 1, n);
  const letra = c => String.fromCharCode(64 + c);
  const regla = (formula, color) => SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied(formula).setBackground(color).setRanges([datos]).build();
  hoja.setConditionalFormatRules([
    regla(`=$${letra(col('Estado'))}2="Ha cogido bono"`, '#cfe8dc'),
    regla(`=$${letra(col('Estado'))}2="No interesado"`, '#e6e2dc'),
    regla(`=$${letra(col('Estado'))}2="Clase hecha"`, '#e8f1ec'),
    regla(`=$${letra(col('Estado'))}2="Clase reservada"`, '#f3ead6'),
    regla(`=AND($B2<>"",$${letra(col('Estado'))}2="Nuevo")`, '#fbf3d5'),
  ]);

  // Anchos de columna
  const anchos = { 'Fecha solicitud': 130, 'Nombre': 150, 'Teléfono': 110, 'Email': 190, 'Horario preferido': 110,
    'Acepta promociones': 95, 'Origen': 110, 'Estado': 130, '¿Ha contestado?': 120, 'Fecha de contacto': 105,
    'Fecha clase gratis': 105, '¿Vino a la clase?': 105, '¿Ha cogido bono?': 120, 'Bono contratado': 150,
    'Atendido por': 110, 'Notas': 280 };
  Object.keys(anchos).forEach(t => hoja.setColumnWidth(col(t), anchos[t]));

  prepararResumen_(libro);
}

function prepararResumen_(libro) {
  const r = libro.getSheetByName(NOMBRE_RESUMEN) || libro.insertSheet(NOMBRE_RESUMEN);
  r.clear();
  const L = c => `${NOMBRE_HOJA}!${String.fromCharCode(64 + col(c))}2:${String.fromCharCode(64 + col(c))}`;
  const filas = [
    ['Clase gratis de Pilates · Resumen', ''],
    ['', ''],
    ['Solicitudes recibidas', `=COUNTA(${L('Nombre')})`],
    ['Pendientes de contactar (Nuevo)', `=COUNTIF(${L('Estado')},"Nuevo")`],
    ['Han contestado', `=COUNTIF(${L('¿Ha contestado?')},"Sí")`],
    ['Clases gratis reservadas', `=COUNT(${L('Fecha clase gratis')})`],
    ['Vinieron a la clase', `=COUNTIF(${L('¿Vino a la clase?')},"Sí")`],
    ['Han cogido bono', `=COUNTIF(${L('¿Ha cogido bono?')},"Sí")`],
    ['', ''],
    ['De los que vinieron, % que coge bono', '=IF(B7=0,0,B8/B7)'],
    ['De todas las solicitudes, % que coge bono', '=IF(B3=0,0,B8/B3)'],
  ];
  r.getRange(1, 1, filas.length, 2).setValues(filas);
  r.getRange('A1').setFontSize(14).setFontWeight('bold').setFontColor('#4f8a76');
  r.getRange('A3:A11').setFontColor('#3b3631');
  r.getRange('B3:B8').setFontWeight('bold').setHorizontalAlignment('center');
  r.getRange('B10:B11').setNumberFormat('0.0%').setFontWeight('bold').setHorizontalAlignment('center');
  r.setColumnWidth(1, 300);
  r.setColumnWidth(2, 110);
}

// Recepción rellena el seguimiento y el Estado avanza solo
function onEdit(e) {
  const hoja = e.range.getSheet();
  if (hoja.getName() !== NOMBRE_HOJA || e.range.getRow() < 2) return;
  const vigiladas = ['¿Ha contestado?', 'Fecha clase gratis', '¿Vino a la clase?', '¿Ha cogido bono?'].map(col);
  if (!vigiladas.includes(e.range.getColumn())) return;
  const fila = e.range.getRow();
  const v = titulo => hoja.getRange(fila, col(titulo)).getValue();
  let estado = v('Estado');
  if (v('¿Ha cogido bono?') === 'Sí') estado = 'Ha cogido bono';
  else if (v('¿Vino a la clase?') === 'Sí') estado = 'Clase hecha';
  else if (v('Fecha clase gratis')) estado = 'Clase reservada';
  else if (v('¿Ha contestado?') === 'Sí') estado = 'Contactado';
  else if (v('¿Ha contestado?') === 'No contesta') estado = 'No contesta';
  if (estado !== v('Estado')) hoja.getRange(fila, col('Estado')).setValue(estado);
}

function obtenerHoja_() {
  const libro = SpreadsheetApp.getActiveSpreadsheet();
  let hoja = libro.getSheetByName(NOMBRE_HOJA);
  if (!hoja) {
    hoja = libro.getSheets()[0];
    hoja.setName(NOMBRE_HOJA);
  }
  if (hoja.getLastRow() === 0) hoja.appendRow(TITULOS);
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
