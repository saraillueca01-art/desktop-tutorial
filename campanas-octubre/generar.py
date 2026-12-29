"""Genera los emails de octubre (inauguración, Pilates y estética) para Mailchimp.

Uso: python3 generar.py  (crea los .html en esta carpeta y vistas previas en vista-previa/)
"""
import base64, os

BASE = 'https://saraillueca01-art.github.io/desktop-tutorial'
LANDING = BASE + '/facial-luminus/'
from urllib.parse import quote
WA = 'https://wa.me/34648795983?text='
def wa(msg): return WA + quote(msg)
WA_LUMINUS = wa('Hola, vengo del email y quiero mi LUMINUS 😊')
from precios import email_precios, WA_RSVP

TEMAS = {
    'chakra': dict(fondo='#f4f1ea', tinta='#1d1d1b', suave='#6b6760', linea='#ece5d6', acento='#bf9628',
                   acento_texto='#8f6d14', claro='#faf6ea', boton_texto='#1d1d1b', barra='#1d1d1b', barra_texto='#e2be4a',
                   logo=BASE + '/facial-luminus/media/logo-chakra.png', logo_w=107, logo_h=120,
                   logo_alt='Chakra Wellness Center by Espai Vital'),
    'pilates': dict(fondo='#f1f6f4', tinta='#575855', suave='#6f716d', linea='#dde9e4', acento='#7db7a3',
                    acento_texto='#4f8a76', claro='#eaf4f0', boton_texto='#ffffff', barra='#575855', barra_texto='#bfe0d4',
                    logo=BASE + '/campanas-octubre/media/logo-espai-pilates.png', logo_w=220, logo_h=94,
                    logo_alt='Espai Pilates Reformer'),
    'espai': dict(fondo='#eef5fa', tinta='#1f3458', suave='#5d6b80', linea='#d9e6f0', acento='#8fcdee',
                  acento_texto='#2f6f99', claro='#eaf6fc', boton_texto='#1f3458', barra='#1f3458', barra_texto='#8fcdee',
                  logo=BASE + '/campanas-octubre/media/logo-espai-vital.png', logo_w=220, logo_h=72,
                  logo_alt='Espai Vital · Fisioteràpia i Estètica'),
}


def boton(t, texto, url):
    return f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
                  <td align="center" bgcolor="{t['acento']}" style="border-radius:4px;background:{t['acento']};">
                    <a href="{url}" style="display:inline-block;padding:18px 34px;font-size:13px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{t['boton_texto']};text-decoration:none;">{texto}</a>
                  </td></tr></table>'''


def caja(t, filas):
    celdas = ''.join(f'<p style="margin:0;padding:10px 0;border-bottom:1px solid {t["linea"]};font-size:16px;line-height:1.5;color:{t["tinta"]};">{f}</p>' for f in filas)
    return f'''<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{t['claro']};border:1px solid {t['linea']};border-radius:12px;">
                <tr><td style="padding:14px 24px 18px;">{celdas}</td></tr></table>'''


def email(tema, titulo, preheader, barra, kicker, h1, intro, cuerpo, pie_nombre, pie_dir, pie_tel, pie_mail):
    t = TEMAS[tema]
    return f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>{titulo}</title>
  <style>
    body {{ margin: 0; padding: 0; background: {t['fondo']}; }}
    a {{ color: {t['acento_texto']}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .h1 {{ font-size: 36px !important; }}
      .price {{ font-size: 60px !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{t['fondo']};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">{preheader}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{t['fondo']};">
    <tr>
      <td align="center" style="padding:24px 12px;">
        <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;color:{t['tinta']};">
          <tr>
            <td align="center" style="background:{t['fondo']};padding:0 0 10px;font-size:11px;color:{t['suave']};">
              ¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{t['suave']};">Ábrelo en el navegador</a>
            </td>
          </tr>
          <tr>
            <td align="center" style="background:{t['barra']};color:{t['barra_texto']};font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;padding:12px 16px;">{barra}</td>
          </tr>
          <tr>
            <td align="center" style="padding:32px 24px 8px;">
              <img src="{t['logo']}" width="{t['logo_w']}" height="{t['logo_h']}" alt="{t['logo_alt']}" style="display:block;border:0;width:{t['logo_w']}px;height:{t['logo_h']}px;">
            </td>
          </tr>
          <tr>
            <td class="px" align="center" style="padding:28px 48px 8px;">
              <p style="margin:0 0 12px;font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{t['acento_texto']};">{kicker}</p>
              <h1 class="h1" style="margin:0;font-size:44px;line-height:1.1;font-weight:normal;letter-spacing:-1px;color:{t['tinta']};">{h1}</h1>
              <p style="margin:18px 0 0;font-size:17px;line-height:1.6;color:{t['suave']};">{intro}</p>
            </td>
          </tr>
{cuerpo(t)}
          <tr>
            <td align="center" style="padding:28px 24px 32px;font-size:12px;line-height:1.7;color:{t['suave']};border-top:1px solid {t['linea']};">
              <strong style="color:{t['tinta']};">{pie_nombre}</strong><br>
              {pie_dir}<br>
              <a href="tel:{pie_tel.replace(' ', '')}" style="color:{t['suave']};">{pie_tel}</a> · <a href="mailto:{pie_mail}" style="color:{t['suave']};">{pie_mail}</a><br><br>
              Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
              <a href="*|UPDATE_PROFILE|*" style="color:{t['suave']};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{t['suave']};">Darme de baja</a>
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
'''


# ---------- 1. Inauguración (Chakra) ----------
CAL = ('https://calendar.google.com/calendar/render?action=TEMPLATE'
       '&text=Inauguraci%C3%B3n%20Espai%20Pilates%20Reformer%20%2B%20Chakra%20Wellness%20Center'
       '&dates=20261026T180000/20261026T210000&ctz=Europe/Madrid'
       '&location=C%2F%20Calpe%205%2C%20Benissa')


def cuerpo_inauguracion(t):
    luminus = ['✦&nbsp; Diagnóstico facial con escáner', '✦&nbsp; Limpieza coreana y Lemon Gommage',
               '✦&nbsp; Masaje lifting Kobido', '✦&nbsp; Vitamina C liposomada',
               '✦&nbsp; Oxígeno Repair + ultrasonidos', '✦&nbsp; Mascarilla despigmentante', '✦&nbsp; Masaje de manos']
    return f'''          <tr>
            <td class="px" style="padding:28px 40px 0;">
              {caja(t, ['🗓️&nbsp; <strong>Lunes, 26 de octubre</strong>', '⏰&nbsp; A partir de las <strong>18:00 h</strong>', '📍&nbsp; <strong>C/ Benidoleig 31, Benissa</strong> · junto a Espai Vital'])}
            </td>
          </tr>
          <tr>
            <td align="center" style="padding:28px 24px 8px;">
              {boton(t, 'Añadir a mi calendario', CAL)}
              <p style="margin:12px 0 0;font-size:13px;color:{t['suave']};">Una tarde llena de experiencias y sorpresas</p>
            </td>
          </tr>
          <tr>
            <td class="px" style="padding:44px 40px 0;">
              <a href="{WA_LUMINUS}" style="text-decoration:none;">
                <img src="{BASE}/facial-luminus/media/email-mascarilla.jpg" width="520" alt="Tratamiento facial Luminus" style="display:block;border:0;width:100%;max-width:520px;height:auto;border-radius:12px;">
              </a>
            </td>
          </tr>
          <tr>
            <td class="px" align="center" style="padding:28px 48px 0;">
              <p style="margin:0 0 10px;font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{t['acento_texto']};">Para celebrarlo</p>
              <p style="margin:0;font-size:30px;line-height:1.2;color:{t['tinta']};">Presentamos LUMINUS, nuestro nuevo facial</p>
              <p style="margin:14px 0 0;font-size:16px;line-height:1.6;color:{t['suave']};">Después del verano la piel puede verse apagada, con manchas y sin luz. LUMINUS es un ritual facial de 75 minutos para devolverle a tu rostro luz, frescura y vitalidad.</p>
            </td>
          </tr>
          <tr>
            <td class="px" style="padding:24px 48px 0;">
              {''.join(f'<p style="margin:0;padding:9px 0;border-bottom:1px solid {t["linea"]};font-size:15px;line-height:1.5;color:{t["tinta"]};">{x}</p>' for x in luminus)}
            </td>
          </tr>
          <tr>
            <td class="px" align="center" style="padding:28px 40px 0;">
              <p style="margin:0;font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{t['acento_texto']};">Precio especial de lanzamiento</p>
              <p class="price" style="margin:8px 0 6px;font-size:72px;line-height:1;color:{t['acento']};">59&nbsp;€</p>
              <p style="margin:0;font-size:15px;color:{t['suave']};">75 minutos de cuidado para ti · Plazas limitadas</p>
            </td>
          </tr>
          <tr>
            <td align="center" style="padding:24px 24px 8px;">
              {boton(t, 'Reservar mi LUMINUS', WA_LUMINUS)}
              <p style="margin:12px 0 0;font-size:13px;color:{t['suave']};">Te abrimos WhatsApp con el mensaje ya escrito</p>
            </td>
          </tr>
          <tr>
            <td class="px" align="center" style="padding:24px 48px 36px;">
              <p style="margin:0;font-size:14px;line-height:1.6;color:{t['suave']};">Y este año, para las manchas más rebeldes, también tenemos <strong style="color:{t['tinta']};">tecnología láser DPL</strong>.</p>
            </td>
          </tr>
          <tr>
            <td align="center" style="background:{t['barra']};padding:34px 24px;">
              <p style="margin:0 0 6px;font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{t['barra_texto']};">Lunes 26 de octubre · 18:00 h</p>
              <p style="margin:0;font-size:20px;color:#ffffff;">Un espacio para volver a ti. ¡Te esperamos!</p>
            </td>
          </tr>'''


# ---------- 2 y 3. Subida de precios (Espai Vital) ----------
def cuerpo_precios(servicio, mensaje_wa):
    def f(t):
        mail = wa(mensaje_wa)
        return f'''          <tr>
            <td class="px" style="padding:28px 40px 0;">
              {caja(t, ['✓&nbsp; Mantienes el <strong>precio actual</strong>', '✓&nbsp; Válido para quien reserve o contrate <strong>hasta el domingo 25 de octubre</strong>', '✓&nbsp; A partir del lunes 26 se aplican las nuevas tarifas'])}
            </td>
          </tr>
          <tr>
            <td align="center" style="padding:28px 24px 8px;">
              {boton(t, 'Quiero mantener mi precio', mail)}
              <p style="margin:14px 0 0;font-size:14px;line-height:1.6;color:{t['suave']};">Te abrimos WhatsApp con el mensaje ya escrito. También puedes escribirnos al <a href="{mail}" style="color:{t['tinta']};font-weight:bold;">648 79 59 83</a>.</p>
            </td>
          </tr>
          <tr>
            <td class="px" align="center" style="padding:32px 48px 36px;">
              <p style="margin:0;font-size:16px;line-height:1.6;color:{t['suave']};">Gracias por confiar en nosotros. Queremos que sigas disfrutando de {servicio} con las mejores condiciones.</p>
            </td>
          </tr>
          <tr>
            <td align="center" style="background:{t['claro']};padding:30px 24px;">
              <p style="margin:0 0 6px;font-size:11px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{t['acento_texto']};">Y no te pierdas</p>
              <p style="margin:0;font-size:17px;line-height:1.5;color:{t['tinta']};">La inauguración del nuevo centro Espai Pilates Reformer y Chakra Wellness Center<br><strong>Lunes 26 de octubre · 18:00 h · C/ Benidoleig 31</strong></p>
            </td>
          </tr>'''
    return f


def email_invitacion():
    """Invitación a la inauguración: estilo elegante negro y dorado."""
    G = '#c9a43a'; GL = '#e2be4a'; N = '#141413'; C = '#f7f2e8'; T = '#1d1d1b'; S = '#6b6760'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    luminus = ['Diagnóstico facial con escáner', 'Limpieza coreana y Lemon Gommage', 'Masaje lifting Kobido',
               'Vitamina C liposomada', 'Oxígeno Repair + ultrasonidos', 'Mascarilla despigmentante', 'Masaje de manos']
    lista = ''.join(f'<tr><td style="padding:9px 0;border-bottom:1px solid #e8dfcc;font-family:{sans};font-size:15px;color:{T};"><span style="color:{G};">—</span>&nbsp;&nbsp;{x}</td></tr>' for x in luminus)
    def btn(texto, url, fondo=G, color=N):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};"><a href="{url}" style="display:inline-block;padding:17px 36px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Te invitamos a nuestra inauguración</title>
  <style>
    body {{ margin: 0; padding: 0; background: #e9e4da; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 28px !important; padding-right: 28px !important; }}
      .big {{ font-size: 30px !important; letter-spacing: 3px !important; }}
      .wide {{ letter-spacing: 4px !important; }}
      .day {{ font-size: 96px !important; }}
      .price {{ font-size: 60px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:#e9e4da;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Lunes 26 de octubre a las 18:00 h. Te esperamos para celebrarlo juntos.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#e9e4da;">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">

        <tr><td align="center" style="padding:0 0 10px;background:#e9e4da;font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <!-- Cartel -->
        <tr><td style="padding:0;background:{N};">
          <a href="{WA_RSVP}" style="text-decoration:none;"><img src="{BASE}/campanas-octubre/media/cartel-inauguracion.jpg" width="600" alt="Inauguración · Lunes 26 de octubre a partir de las 18:00 h · C/ Calpe 5, Benissa, junto a Espai Vital" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a>
        </td></tr>

        <!-- Detalles -->
        <tr><td class="px" align="center" bgcolor="{N}" style="background:{N};padding:44px 48px 48px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GL};">Te esperamos</p>
          <p style="margin:14px 0 0;font-family:{serif};font-size:26px;line-height:1.4;color:#ffffff;">Una tarde de bienestar, experiencias<br><em style="color:{GL};">y muchas sorpresas</em></p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:28px auto 0;"><tr><td width="64" style="border-top:1px solid {G};font-size:0;line-height:0;">&nbsp;</td></tr></table>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:26px 0 0;"><tr>
            <td width="33%" align="center" valign="top" style="padding:0 6px;font-family:{sans};">
              <p style="margin:0;font-size:10px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GL};">Cuándo</p>
              <p style="margin:8px 0 0;font-family:{serif};font-size:18px;line-height:1.3;color:#ffffff;">Lunes 26<br>de octubre</p>
            </td>
            <td width="33%" align="center" valign="top" style="padding:0 6px;border-left:1px solid #3a3833;border-right:1px solid #3a3833;font-family:{sans};">
              <p style="margin:0;font-size:10px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GL};">Hora</p>
              <p style="margin:8px 0 0;font-family:{serif};font-size:18px;line-height:1.3;color:#ffffff;">A partir de<br>las 18:00 h</p>
            </td>
            <td width="33%" align="center" valign="top" style="padding:0 6px;font-family:{sans};">
              <p style="margin:0;font-size:10px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GL};">Dónde</p>
              <p style="margin:8px 0 0;font-family:{serif};font-size:18px;line-height:1.3;color:#ffffff;">C/ Calpe 5<br>Benissa</p>
            </td>
          </tr></table>
          <p style="margin:18px 0 0;font-family:{sans};font-size:13px;color:#9c968b;">Junto a Espai Vital</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:32px auto 0;"><tr><td>{btn('Confirmar asistencia', WA_RSVP)}</td></tr></table>
          <p style="margin:16px 0 0;font-family:{sans};font-size:13px;"><a href="{CAL}" style="color:#d8d2c6;">Añadir a mi calendario</a></p>
        </td></tr>

        <!-- LUMINUS -->
        <tr><td bgcolor="{C}" style="background:{C};padding:0;">
          <a href="{LANDING}?utm_source=email-inauguracion" style="text-decoration:none;"><img src="{BASE}/facial-luminus/media/email-mascarilla.jpg" width="600" alt="Tratamiento facial LUMINUS" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a>
        </td></tr>
        <tr><td class="px" align="center" bgcolor="{C}" style="background:{C};padding:40px 56px 8px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:#8f6d14;">Para celebrarlo presentamos</p>
          <p class="big" style="margin:14px 0 0;font-family:{serif};font-size:50px;line-height:1;letter-spacing:10px;color:{T};">LUMINUS</p>
          <p style="margin:10px 0 0;font-family:{serif};font-style:italic;font-size:18px;color:{S};">Nuestro nuevo ritual facial de 75 minutos</p>
          <p style="margin:20px 0 0;font-family:{sans};font-size:16px;line-height:1.7;color:{S};">Para devolver a tu rostro la luz, la frescura y la vitalidad que el verano se llevó.</p>
        </td></tr>
        <tr><td class="px" bgcolor="{C}" style="background:{C};padding:22px 80px 0;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{lista}</table>
        </td></tr>
        <tr><td class="px" align="center" bgcolor="{C}" style="background:{C};padding:36px 48px 44px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#8f6d14;">Precio especial de lanzamiento</p>
          <p class="price" style="margin:10px 0 4px;font-family:{serif};font-size:72px;line-height:1;color:{G};">59&nbsp;€</p>
          <p style="margin:0 0 26px;font-family:{sans};font-size:15px;line-height:1.5;color:{T};">Reserva tu cita de LUMINUS <strong>antes de que se agoten</strong>.<br><span style="color:{S};font-size:14px;">Las plazas son limitadas y pueden agotarse antes de la inauguración.</span></p>
          {btn('Reservar mi cita', LANDING + '?utm_source=email-inauguracion', N, GL)}
          <p style="margin:28px 0 0;font-family:{sans};font-size:14px;line-height:1.6;color:{S};">Y para las manchas más rebeldes, este año contamos con <strong style="color:{T};">láser DPL</strong>.</p>
        </td></tr>

        <tr><td align="center" bgcolor="{N}" style="background:{N};padding:30px 24px;">
          <p style="margin:0;font-family:{serif};font-style:italic;font-size:20px;color:#ffffff;">Nos encantará verte allí</p>
          <p style="margin:8px 0 0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GL};">Lunes 26 de octubre · 18:00 h</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};">
          <strong style="color:{T};">Chakra Wellness Center by Espai Vital</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Cambio de fecha de la inauguración ----------
CAL_2NOV = ('https://calendar.google.com/calendar/render?action=TEMPLATE'
            '&text=Inauguraci%C3%B3n%20Espai%20Pilates%20Reformer%20%2B%20Chakra%20Wellness%20Center'
            '&dates=20261102T180000/20261102T210000&ctz=Europe/Madrid'
            '&location=C%2F%20Calpe%205%2C%20Benissa')
WA_RSVP_2NOV = wa('Hola, vengo del email y confirmo mi asistencia a la inauguración del lunes 2 de noviembre 😊')


def email_nueva_fecha():
    """Aviso del cambio de fecha: la inauguración pasa al lunes 2 de noviembre."""
    G = '#c9a43a'; GL = '#e2be4a'; N = '#141413'; C = '#f7f2e8'; T = '#1d1d1b'; S = '#6b6760'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo=G, color=N):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};"><a href="{url}" style="display:inline-block;padding:17px 36px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Cambio de fecha: la inauguración pasa al 2 de noviembre</title>
  <style>
    body {{ margin: 0; padding: 0; background: #e9e4da; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 28px !important; padding-right: 28px !important; }}
      .big {{ font-size: 34px !important; }}
      .day {{ font-size: 100px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:#e9e4da;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">La inauguración pasa del lunes 26 de octubre al lunes 2 de noviembre. Te contamos por qué.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#e9e4da;">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">

        <tr><td align="center" style="padding:0 0 10px;background:#e9e4da;font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 30px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 22px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="176" height="75" alt="Espai Pilates Reformer" class="logo-p" style="display:block;border:0;width:176px;height:75px;"></td>
            <td valign="middle" style="border-left:1px solid #e8dfcc;padding:0 22px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="80" height="90" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:80px;height:90px;"></td>
          </tr></table>
        </td></tr>

        <!-- Cambio de fecha -->
        <tr><td class="px" align="center" bgcolor="{G}" style="background:{G};padding:16px 24px;">
          <p style="margin:0;font-family:{sans};font-size:14px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{N};">⚠&nbsp; Cambio de fecha &nbsp;⚠</p>
        </td></tr>
        <tr><td class="px" align="center" bgcolor="{C}" style="background:{C};padding:40px 40px 44px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{S};">La inauguración ya no es el</p>
          <p style="margin:10px 0 0;font-family:{serif};font-size:30px;line-height:1.2;color:#a39d92;text-decoration:line-through;">Lunes 26 de octubre</p>
          <p style="margin:14px 0 0;font-family:{sans};font-size:30px;line-height:1;color:{G};">&darr;</p>
          <p style="margin:14px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#8f6d14;">Nueva fecha</p>
          <p class="big" style="margin:10px 0 0;font-family:{serif};font-size:44px;line-height:1.15;color:{T};"><strong>Lunes 2 de noviembre</strong></p>
          <p style="margin:12px 0 0;font-family:{sans};font-size:16px;color:{T};">A partir de las <strong>18:00 h</strong> · C/ Calpe 5, Benissa</p>
        </td></tr>

        <!-- Mensaje -->
        <tr><td class="px" align="center" bgcolor="{N}" style="background:{N};padding:58px 52px 50px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GL};">¿Por qué este cambio?</p>
          <p class="big" style="margin:20px 0 0;font-family:{serif};font-size:40px;line-height:1.2;color:#ffffff;">Porque queremos que<br><em style="color:{GL};">vivas algo único…</em></p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:32px auto 0;"><tr><td width="64" style="border-top:1px solid {G};font-size:0;line-height:0;">&nbsp;</td></tr></table>
          <p style="margin:30px 0 0;font-family:{sans};font-size:17px;line-height:1.75;color:#d8d2c6;">Hemos decidido tomarnos <strong style="color:#ffffff;">una semana más</strong> para cuidar cada detalle y preparar una experiencia especial para ti.</p>
          <p style="margin:18px 0 0;font-family:{serif};font-style:italic;font-size:20px;line-height:1.6;color:#ffffff;">Porque no se trata solo de abrir nuestras puertas, sino de recibirte como mereces.</p>
        </td></tr>

        <!-- Fecha -->
        <tr><td class="px" align="center" bgcolor="{C}" style="background:{C};padding:50px 48px 50px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:#8f6d14;">Nos vemos el</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:22px auto 0;"><tr><td align="center" style="border:1px solid {G};padding:20px 46px 22px;background:#ffffff;">
            <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:#8f6d14;">Lunes</p>
            <p class="day" style="margin:4px 0 0;font-family:{serif};font-size:120px;line-height:1;color:{G};">2</p>
            <p style="margin:6px 0 0;font-family:{sans};font-size:13px;font-weight:bold;letter-spacing:7px;text-transform:uppercase;color:{T};">Noviembre</p>
          </td></tr></table>
          <p style="margin:26px 0 0;font-family:{sans};font-size:16px;line-height:1.6;color:{T};">A partir de las <strong>18:00 h</strong><br>C/ Calpe 5 · Benissa · <span style="color:{S};">junto a Espai Vital</span></p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td>{btn('Confirmar asistencia', WA_RSVP_2NOV, N, GL)}</td></tr></table>
          <p style="margin:16px 0 0;font-family:{sans};font-size:13px;"><a href="{CAL_2NOV}" style="color:{T};">Añadir la nueva fecha a mi calendario</a></p>
        </td></tr>

        <!-- Cierre -->
        <tr><td class="px" align="center" style="padding:46px 56px 44px;background:#ffffff;">
          <p style="margin:0;font-family:{serif};font-size:22px;line-height:1.55;color:{T};">Gracias por acompañarnos en este comienzo.</p>
          <p style="margin:10px 0 0;font-family:{serif};font-style:italic;font-size:19px;line-height:1.55;color:{S};">Estamos preparando algo con mucho amor para ti.</p>
          <p style="margin:22px 0 0;font-size:22px;color:{G};">♡</p>
        </td></tr>

        <!-- LUMINUS -->
        <tr><td class="px" align="center" bgcolor="{N}" style="background:{N};padding:34px 44px 38px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GL};">Mientras tanto</p>
          <p style="margin:12px 0 0;font-family:{serif};font-size:22px;line-height:1.45;color:#ffffff;">Reserva ya tu facial <strong style="letter-spacing:3px;">LUMINUS</strong> por <span style="color:{GL};">59&nbsp;€</span></p>
          <p style="margin:8px 0 22px;font-family:{sans};font-size:14px;color:#9c968b;">Precio especial de inauguración · plazas limitadas</p>
          {btn('Reservar mi cita', LANDING + '?utm_source=email-nueva-fecha')}
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};">
          <strong style="color:{T};">Chakra Wellness Center by Espai Vital · Espai Pilates Reformer</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Recordatorio de la inauguración (2 de noviembre) ----------
def email_recordatorio():
    """Recordatorio: la inauguración es el lunes 2 de noviembre."""
    G = '#c9a43a'; GL = '#e2be4a'; N = '#141413'; C = '#f7f2e8'; T = '#1d1d1b'; S = '#6b6760'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo=G, color=N):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};"><a href="{url}" style="display:inline-block;padding:17px 36px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def col(titulo, texto, borde=''):
        return (f'<td width="33%" align="center" valign="top" style="padding:0 6px;{borde}font-family:{sans};">'
                f'<p style="margin:0;font-size:10px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GL};">{titulo}</p>'
                f'<p style="margin:8px 0 0;font-family:{serif};font-size:18px;line-height:1.3;color:#ffffff;">{texto}</p></td>')
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Recuerda: nuestra inauguración es el lunes 2 de noviembre</title>
  <style>
    body {{ margin: 0; padding: 0; background: #e9e4da; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 28px !important; padding-right: 28px !important; }}
      .big {{ font-size: 38px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:#e9e4da;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Lunes 2 de noviembre a partir de las 18:00 h. Una tarde de bienestar, experiencias y muchas sorpresas.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#e9e4da;">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">

        <tr><td align="center" style="padding:0 0 10px;background:#e9e4da;font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 30px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 22px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="176" height="75" alt="Espai Pilates Reformer" class="logo-p" style="display:block;border:0;width:176px;height:75px;"></td>
            <td valign="middle" style="border-left:1px solid #e8dfcc;padding:0 22px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="80" height="90" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:80px;height:90px;"></td>
          </tr></table>
        </td></tr>

        <tr><td align="center" bgcolor="{G}" style="background:{G};padding:14px 24px;">
          <p style="margin:0;font-family:{sans};font-size:13px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{N};">Recordatorio</p>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{N}" style="background:{N};padding:52px 48px 46px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GL};">Recuerda nuestra inauguración</p>
          <p class="big" style="margin:18px 0 0;font-family:{serif};font-size:46px;line-height:1.15;color:#ffffff;">Lunes 2<br><em style="color:{GL};">de noviembre</em></p>
          <p style="margin:18px 0 0;font-family:{sans};font-size:17px;line-height:1.6;color:#d8d2c6;">Te esperamos a partir de las <strong style="color:#ffffff;">18:00 h</strong></p>
        </td></tr>

        <tr><td style="padding:0;background:{N};">
          <a href="{WA_RSVP_2NOV}" style="text-decoration:none;"><img src="{BASE}/campanas-octubre/media/inauguracion-foto.jpg" width="600" alt="Ven a compartir una tarde de bienestar, experiencias y muchas sorpresas. C/ Calpe 5, Benissa, junto a Espai Vital" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a>
        </td></tr>

        <tr><td class="px" align="center" bgcolor="{N}" style="background:{N};padding:42px 40px 48px;">
          <p style="margin:0;font-family:{serif};font-size:24px;line-height:1.45;color:#ffffff;">Una tarde de bienestar, experiencias<br><em style="color:{GL};">y muchas sorpresas</em></p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:26px auto 0;"><tr><td width="64" style="border-top:1px solid {G};font-size:0;line-height:0;">&nbsp;</td></tr></table>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:26px 0 0;"><tr>
            {col('Cuándo', 'Lunes 2<br>de noviembre')}
            {col('Hora', 'A partir de<br>las 18:00 h', 'border-left:1px solid #3a3833;border-right:1px solid #3a3833;')}
            {col('Dónde', 'C/ Calpe 5<br>Benissa')}
          </tr></table>
          <p style="margin:18px 0 0;font-family:{sans};font-size:13px;color:#9c968b;">Junto a Espai Vital</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:32px auto 0;"><tr><td>{btn('Confirmar asistencia', WA_RSVP_2NOV)}</td></tr></table>
          <p style="margin:16px 0 0;font-family:{sans};font-size:13px;"><a href="{CAL_2NOV}" style="color:#d8d2c6;">Añadir a mi calendario</a></p>
        </td></tr>

        <tr><td class="px" align="center" style="padding:44px 56px 42px;background:#ffffff;">
          <p style="margin:0;font-family:{serif};font-size:22px;line-height:1.55;color:{T};">Gracias por acompañarnos en este comienzo.</p>
          <p style="margin:8px 0 0;font-family:{serif};font-style:italic;font-size:19px;line-height:1.55;color:{S};">Nos encantará verte allí.</p>
          <p style="margin:20px 0 0;font-size:22px;color:{G};">♡</p>
        </td></tr>

        <!-- LUMINUS -->
        <tr><td class="px" align="center" bgcolor="{C}" style="background:{C};padding:36px 44px 40px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#8f6d14;">Exclusivo de la inauguración</p>
          <p style="margin:12px 0 0;font-family:{serif};font-size:22px;line-height:1.45;color:{T};">Facial <strong style="letter-spacing:3px;">LUMINUS</strong> por <span style="color:{G};">59&nbsp;€</span></p>
          <p style="margin:8px 0 22px;font-family:{sans};font-size:14px;color:{S};">Plazas limitadas · reserva antes de que se agoten</p>
          {btn('Reservar mi cita', LANDING + '?utm_source=email-recordatorio', N, GL)}
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};">
          <strong style="color:{T};">Chakra Wellness Center by Espai Vital · Espai Pilates Reformer</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Gracias por venir a la inauguración ----------
REEL_INAUGURACION = 'https://www.instagram.com/reel/DfSOF3PoZwF/'
WA_CITA_CHAKRA = wa('Hola, vengo del email y quiero reservar una cita en Chakra Wellness Center 😊')
WA_CLASE_PILATES = wa('Hola, vengo del email y quiero reservar una clase en Espai Pilates Reformer 😊')


def email_gracias():
    """Agradecimiento tras la inauguración y bienvenida a Chakra y a Espai Pilates Reformer."""
    G = '#c9a43a'; GL = '#e2be4a'; N = '#141413'; C = '#f7f2e8'; T = '#1d1d1b'; S = '#6b6760'
    VP = '#7db7a3'; VPT = '#4f8a76'; VPC = '#efe6d4'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo=G, color=N):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};"><a href="{url}" style="display:inline-block;padding:16px 30px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Gracias por acompañarnos</title>
  <style>
    body {{ margin: 0; padding: 0; background: #e9e4da; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 28px !important; padding-right: 28px !important; }}
      .big {{ font-size: 40px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:#e9e4da;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Gracias por venir a nuestra inauguración. Bienvenida a Chakra Wellness Center y a Espai Pilates Reformer.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#e9e4da;">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#ffffff;">

        <tr><td align="center" style="padding:0 0 10px;background:#e9e4da;font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 30px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 22px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="176" height="75" alt="Espai Pilates Reformer" class="logo-p" style="display:block;border:0;width:176px;height:75px;"></td>
            <td valign="middle" style="border-left:1px solid #e8dfcc;padding:0 22px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="80" height="90" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:80px;height:90px;"></td>
          </tr></table>
        </td></tr>

        <!-- Gracias -->
        <tr><td class="px" align="center" bgcolor="{N}" style="background:{N};padding:60px 50px 54px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GL};">Desde el corazón</p>
          <p class="big" style="margin:18px 0 0;font-family:{serif};font-size:52px;line-height:1.1;color:#ffffff;"><em style="color:{GL};">Gracias</em></p>
          <p style="margin:14px 0 0;font-family:{serif};font-size:22px;line-height:1.45;color:#ffffff;">por acompañarnos en nuestra inauguración</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td width="64" style="border-top:1px solid {G};font-size:0;line-height:0;">&nbsp;</td></tr></table>
          <p style="margin:28px 0 0;font-family:{sans};font-size:17px;line-height:1.75;color:#d8d2c6;">Fue una tarde muy especial y tenerte con nosotros la hizo todavía mejor. Gracias por cada sonrisa, cada abrazo y cada palabra bonita.</p>
          <p style="margin:18px 0 0;font-family:{serif};font-style:italic;font-size:20px;line-height:1.6;color:#ffffff;">Esto solo acaba de empezar.</p>
        </td></tr>

        <!-- Vídeo -->
        <tr><td style="padding:0;background:{N};">
          <a href="{REEL_INAUGURACION}" style="text-decoration:none;"><img src="{BASE}/campanas-octubre/media/video-inauguracion.jpg" width="600" alt="Ver el vídeo de nuestra inauguración" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a>
        </td></tr>
        <tr><td align="center" bgcolor="{N}" style="background:{N};padding:26px 24px 44px;">
          {btn('Ver el vídeo', REEL_INAUGURACION)}
        </td></tr>

        <!-- Bienvenida -->
        <tr><td class="px" align="center" style="padding:48px 48px 10px;background:#ffffff;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:#8f6d14;">Te damos la bienvenida a</p>
          <p style="margin:12px 0 0;font-family:{serif};font-size:26px;line-height:1.35;color:{T};">dos espacios pensados<br><em>para volver a ti</em></p>
        </td></tr>

        <!-- Chakra -->
        <tr><td class="px" style="padding:30px 40px 0;background:#ffffff;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" bgcolor="#ffffff" style="background:#ffffff;border:1px solid #e8dfcc;border-top:3px solid {G};padding:34px 28px 36px;">
              <img src="{BASE}/facial-luminus/media/logo-chakra.png" width="62" height="70" alt="Chakra Wellness Center" style="display:block;border:0;width:62px;height:70px;margin:0 auto;">
              <p style="margin:16px 0 0;font-family:{serif};font-size:24px;color:{T};">Chakra Wellness Center</p>
              <p style="margin:4px 0 0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:#8f6d14;">by Espai Vital</p>
              <p style="margin:16px 0 22px;font-family:{sans};font-size:15px;line-height:1.7;color:{S};">Tu nuevo refugio de bienestar y belleza en Benissa: tratamientos faciales y corporales para cuidarte por dentro y por fuera.</p>
              {btn('Reservar mi cita', WA_CITA_CHAKRA, N, GL)}
            </td>
          </tr></table>
        </td></tr>

        <!-- Pilates -->
        <tr><td class="px" style="padding:18px 40px 0;background:#ffffff;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" bgcolor="#ffffff" style="background:#ffffff;border:1px solid #dde9e4;border-top:3px solid {VP};padding:34px 28px 36px;">
              <img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="190" height="81" alt="Espai Pilates Reformer" style="display:block;border:0;width:190px;height:81px;margin:0 auto;">
              <p style="margin:16px 0 0;font-family:{serif};font-size:24px;color:#3f403d;">Espai Pilates Reformer</p>
              <p style="margin:16px 0 22px;font-family:{sans};font-size:15px;line-height:1.7;color:{S};">Renovado para ti: un espacio para moverte, fortalecerte y sentirte bien en cada clase.</p>
              {btn('Reservar mi clase', WA_CLASE_PILATES, VP, '#ffffff')}
            </td>
          </tr></table>
        </td></tr>

        <!-- Cierre -->
        <tr><td class="px" align="center" style="padding:46px 56px 44px;background:#ffffff;">
          <p style="margin:0;font-family:{serif};font-size:22px;line-height:1.55;color:{T};">Estamos aquí para acompañarte.</p>
          <p style="margin:8px 0 0;font-family:{serif};font-style:italic;font-size:19px;line-height:1.55;color:{S};">Nos vemos muy pronto.</p>
          <p style="margin:20px 0 0;font-size:22px;color:{G};">♡</p>
        </td></tr>

        <tr><td align="center" bgcolor="{N}" style="background:{N};padding:26px 24px;">
          <p style="margin:0;font-family:{sans};font-size:13px;line-height:1.8;color:#d8d2c6;">C/ Calpe 5 · Benissa · junto a Espai Vital<br>WhatsApp <a href="{WA_CITA_CHAKRA}" style="color:{GL};font-weight:bold;text-decoration:none;">648 79 59 83</a></p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};">
          <strong style="color:{T};">Chakra Wellness Center by Espai Vital · Espai Pilates Reformer</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Bienvenida a Adri, nuevo recepcionista (paleta crema) ----------
# Cambiar por el enlace del reel de Adri cuando esté subido
REEL_ADRI = 'https://www.instagram.com/reel/DfrzjqapUvP/'
WA_RECEPCION = wa('Hola Adri, vengo del email y quiero reservar una cita 😊')


def email_bienvenida_adri():
    """Presenta a Adri, el nuevo recepcionista. Paleta crema."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; G = '#b8955a'; GT = '#8c6c38'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo=T, color=CR):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{url}" style="display:inline-block;padding:16px 34px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def fila(icono, titulo, texto):
        return (f'<tr><td width="44" valign="top" style="padding:14px 0;font-size:20px;">{icono}</td>'
                f'<td valign="top" style="padding:14px 0;border-bottom:1px solid {LN};font-family:{sans};">'
                f'<strong style="font-size:15px;color:{T};">{titulo}</strong><br>'
                f'<span style="font-size:14px;line-height:1.6;color:{S};">{texto}</span></td></tr>')
    filas = (fila('🗓️', 'Reservar tus citas', 'En Chakra Wellness Center y en Espai Pilates Reformer.')
             + fila('💬', 'Resolver tus dudas', 'Sobre tratamientos, clases, bonos y horarios.')
             + fila('🤍', 'Recibirte con una sonrisa', 'Cada vez que vengas a vernos.'))
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Te presentamos a Adri</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 28px !important; padding-right: 28px !important; }}
      .big {{ font-size: 40px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Hay una cara nueva en recepción. Te presentamos a Adri, que te ayudará con tus citas y tus dudas.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 28px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 22px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="176" height="75" alt="Espai Pilates Reformer" class="logo-p" style="display:block;border:0;width:176px;height:75px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 22px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="80" height="90" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:80px;height:90px;"></td>
          </tr></table>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:52px 48px 50px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GT};">Una cara nueva en recepción</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr>
            <td align="center"><img src="{BASE}/campanas-octubre/media/adri-avatar-2.jpg" width="160" height="160" alt="Adri" style="display:block;border:0;width:160px;height:160px;"></td>
          </tr></table>
          <p class="big" style="margin:26px 0 0;font-family:{serif};font-size:46px;line-height:1.15;color:{T};">Te presentamos<br>a <em style="color:{G};">Adri</em></p>
          <p style="margin:18px 0 0;font-family:{sans};font-size:17px;line-height:1.7;color:{S};">Nuestro nuevo recepcionista ya forma parte del equipo y está deseando conocerte.</p>
        </td></tr>

        <!-- Vídeo -->
        <tr><td class="px" align="center" style="padding:44px 48px 0;background:{CR};">
          <a href="{REEL_ADRI}" style="text-decoration:none;"><img src="{BASE}/campanas-octubre/media/video-adri-2.jpg" width="504" alt="Conoce a Adri: ver el vídeo" style="display:block;border:0;width:100%;max-width:504px;height:auto;"></a>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:22px auto 0;"><tr><td>{btn('Ver el vídeo', REEL_ADRI, G, '#ffffff')}</td></tr></table>
        </td></tr>

        <!-- Qué hace -->
        <tr><td class="px" style="padding:44px 56px 10px;background:{CR};">
          <p style="margin:0 0 6px;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GT};">Adri estará aquí para</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{filas}</table>
        </td></tr>

        <tr><td class="px" align="center" style="padding:40px 48px 48px;background:{CR};">
          <p style="margin:0 0 24px;font-family:{serif};font-style:italic;font-size:21px;line-height:1.5;color:{T};">La próxima vez que vengas,<br>¡pásate a saludarle!</p>
          {btn('Escribir a recepción', WA_RECEPCION)}
          <p style="margin:14px 0 0;font-family:{sans};font-size:14px;color:{S};">WhatsApp <a href="{WA_RECEPCION}" style="color:{T};font-weight:bold;text-decoration:none;">648 79 59 83</a></p>
        </td></tr>

        <tr><td align="center" bgcolor="{CR2}" style="background:{CR2};padding:30px 24px;">
          <p style="margin:0;font-family:{serif};font-style:italic;font-size:19px;color:{T};">Bienvenido al equipo, Adri</p>
          <p style="margin:10px 0 0;font-size:20px;color:{G};">♡</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};">
          <strong style="color:{T};">Chakra Wellness Center by Espai Vital · Espai Pilates Reformer</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Bons Consum Benissa (Navidad 2026, paleta crema) ----------
WA_BONS = wa('Hola, vengo del email y quiero usar mis Bons Consum 😊')
BONS_WEB = 'https://bonsconsum.benissa.com'


def email_bons_consum():
    """Los Bons Consum de Benissa se pueden gastar en Chakra, Espai Pilates y Espai Vital."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; G = '#b8955a'; GT = '#8c6c38'; R = '#a8322d'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo=T, color=CR):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{url}" style="display:inline-block;padding:16px 34px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def centro(logo, w, h, alt, nombre, texto, color):
        return (f'<tr><td class="px" style="padding:0 40px 16px;background:{CR};">'
                f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td align="center" bgcolor="#ffffff" style="background:#ffffff;border:1px solid {LN};border-top:3px solid {color};padding:26px 24px 26px;">'
                f'<img src="{logo}" width="{w}" height="{h}" alt="{alt}" style="display:block;border:0;width:{w}px;height:{h}px;margin:0 auto;">'
                f'<p style="margin:12px 0 0;font-family:{serif};font-size:21px;color:{T};">{nombre}</p>'
                f'<p style="margin:8px 0 0;font-family:{sans};font-size:14px;line-height:1.6;color:{S};">{texto}</p>'
                f'</td></tr></table></td></tr>')
    centros = (centro(BASE + '/facial-luminus/media/logo-chakra.png', 62, 70, 'Chakra Wellness Center', 'Chakra Wellness Center',
                      'Tratamientos faciales y corporales para cuidarte por dentro y por fuera.', G)
               + centro(BASE + '/campanas-octubre/media/logo-espai-pilates.png', 176, 75, 'Espai Pilates Reformer', 'Espai Pilates Reformer',
                        'Tus clases y planes de Pilates Reformer.', '#7db7a3')
               + centro(BASE + '/campanas-octubre/media/logo-espai-vital.png', 190, 62, 'Espai Vital', 'Espai Vital',
                        'Fisioterapia y estética.', '#8fcdee'))
    def paso(n, titulo, texto):
        return (f'<tr><td width="46" valign="top" style="padding:14px 0;">'
                f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td width="32" height="32" align="center" bgcolor="{G}" style="background:{G};border-radius:16px;font-family:{sans};font-size:14px;font-weight:bold;color:#ffffff;">{n}</td></tr></table></td>'
                f'<td valign="top" style="padding:14px 0;border-bottom:1px solid {LN};font-family:{sans};">'
                f'<strong style="font-size:15px;color:{T};">{titulo}</strong><br>'
                f'<span style="font-size:14px;line-height:1.6;color:{S};">{texto}</span></td></tr>')
    pasos = (paso('1', 'Por cada bono de 25 €, gasta al menos 50 €', 'Por ejemplo, con 1 bono de 25 € la compra mínima es de 50 €.')
             + paso('2', 'Puedes juntar varios bonos en una misma compra', 'Sin límite de compras: hasta 6 bonos, 150 € en total.')
             + paso('3', 'Para mayores de edad empadronados en Benissa', 'Consulta todas las condiciones en bonsconsum.benissa.com.'))
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Usa tus Bons Consum en Chakra, Espai Pilates y Espai Vital</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .big {{ font-size: 40px !important; }}
      .huge {{ font-size: 64px !important; }}
      .col {{ display: block !important; width: 100% !important; box-sizing: border-box; }}
      .gap {{ display: block !important; width: 100% !important; height: 12px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Del 16 de noviembre al 10 de diciembre, hasta 150 € en Bons Consum para cuidarte en Chakra, Espai Pilates y Espai Vital.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 28px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 22px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="176" height="75" alt="Espai Pilates Reformer" class="logo-p" style="display:block;border:0;width:176px;height:75px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 22px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="80" height="90" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:80px;height:90px;"></td>
          </tr></table>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:52px 44px 50px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{R};">✦ Bons Consum Benissa ✦</p>
          <p class="big" style="margin:18px 0 0;font-family:{serif};font-size:44px;line-height:1.15;color:{T};">Esta Navidad,<br><em style="color:{G};">cuídate con tus bonos</em></p>
          <p style="margin:20px 0 0;font-family:{sans};font-size:17px;line-height:1.7;color:{S};">Puedes gastar tus <strong style="color:{T};">Bons Consum</strong> en <strong style="color:{T};">Chakra Wellness Center</strong>, <strong style="color:{T};">Espai Pilates Reformer</strong> y <strong style="color:{T};">Espai Vital</strong>.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td align="center" bgcolor="{CR}" style="background:{CR};border:1px solid {G};padding:22px 40px 24px;">
            <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Te damos hasta</p>
            <p class="huge" style="margin:6px 0 0;font-family:{serif};font-size:80px;line-height:1;color:{R};">150&nbsp;€</p>
            <p style="margin:8px 0 0;font-family:{sans};font-size:13px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{T};">En 6 bonos de 25 €</p>
          </td></tr></table>
          <p style="margin:26px 0 0;font-family:{sans};font-size:15px;color:{T};">📅 Del <strong>16 de noviembre</strong> al <strong>10 de diciembre</strong></p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:28px auto 0;"><tr><td>{btn('Reservar con mis bonos', WA_BONS)}</td></tr></table>
        </td></tr>

        <!-- Dónde -->
        <tr><td class="px" align="center" style="padding:46px 44px 22px;background:{CR};">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Úsalos en nuestros tres centros</p>
        </td></tr>
        {centros}

        <!-- Ejemplo -->
        <tr><td class="px" style="padding:26px 40px 0;background:{CR};">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" bgcolor="{CR2}" style="background:{CR2};padding:30px 24px;">
              <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Un ejemplo</p>
              <p style="margin:12px 0 0;font-family:{serif};font-size:22px;line-height:1.5;color:{T};">Tratamiento o plan de <strong>100&nbsp;€</strong><br>+ 2 bonos de 25&nbsp;€<br>= pagas solo <strong style="color:{R};">50&nbsp;€</strong></p>
            </td>
          </tr></table>
        </td></tr>

        <!-- Cómo funciona -->
        <tr><td class="px" style="padding:40px 56px 10px;background:{CR};">
          <p style="margin:0 0 4px;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GT};">Cómo funcionan</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{pasos}</table>
        </td></tr>

        <tr><td class="px" align="center" style="padding:38px 48px 48px;background:{CR};">
          <p style="margin:0 0 24px;font-family:{serif};font-style:italic;font-size:21px;line-height:1.5;color:{T};">Date ese capricho que llevas tiempo pensando.<br>Solo hasta el 10 de diciembre.</p>
          {btn('Reservar con mis bonos', WA_BONS)}
          <p style="margin:14px 0 0;font-family:{sans};font-size:14px;color:{S};">WhatsApp <a href="{WA_BONS}" style="color:{T};font-weight:bold;text-decoration:none;">648 79 59 83</a> · <a href="{BONS_WEB}" style="color:{S};">Condiciones de los bonos</a></p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};border-top:1px solid {LN};">
          <strong style="color:{T};">Chakra Wellness Center · Espai Pilates Reformer · Espai Vital</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Recordatorio Bons Consum: ¿aún no los has gastado? ----------
WA_BONS_REC = wa('Hola, vengo del email y quiero gastar mis Bons Consum antes del 10 de diciembre 😊')


def email_bons_recordatorio():
    """Recordatorio para gastar los Bons Consum antes del 10 de diciembre."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; G = '#b8955a'; GT = '#8c6c38'; R = '#a8322d'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo=T, color=CR):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{url}" style="display:inline-block;padding:16px 34px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def idea(icono, centro, texto, color):
        return (f'<tr><td class="px" style="padding:0 40px 14px;background:{CR};">'
                f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td width="60" align="center" valign="middle" bgcolor="#ffffff" style="background:#ffffff;border:1px solid {LN};border-left:3px solid {color};font-size:24px;padding:20px 0;">{icono}</td>'
                f'<td valign="middle" bgcolor="#ffffff" style="background:#ffffff;border:1px solid {LN};border-left:0;padding:18px 20px;font-family:{sans};">'
                f'<strong style="font-family:{serif};font-size:19px;font-weight:normal;color:{T};">{centro}</strong><br>'
                f'<span style="font-size:14px;line-height:1.6;color:{S};">{texto}</span></td>'
                f'</tr></table></td></tr>')
    ideas = (idea('✨', 'Chakra Wellness Center', 'Ese tratamiento facial o corporal que te mereces antes de las fiestas.', G)
             + idea('🧘', 'Espai Pilates Reformer', 'Tu plan de Pilates para llegar a enero con energía.', '#7db7a3')
             + idea('💙', 'Espai Vital', 'Tu sesión de fisioterapia o de estética.', '#8fcdee'))
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>¿Aún no has gastado tus Bons Consum?</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .big {{ font-size: 38px !important; }}
      .day {{ font-size: 96px !important; }}
      .logo-p {{ width: 130px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Tienes hasta el 10 de diciembre. Úsalos en Chakra, Espai Pilates o Espai Vital antes de que caduquen.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 28px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 22px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="176" height="75" alt="Espai Pilates Reformer" class="logo-p" style="display:block;border:0;width:176px;height:75px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 22px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="80" height="90" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:80px;height:90px;"></td>
          </tr></table>
        </td></tr>

        <tr><td align="center" bgcolor="{R}" style="background:{R};padding:13px 24px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#ffffff;">⏳ Últimos días · Bons Consum Benissa</p>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:50px 44px 48px;">
          <p class="big" style="margin:0;font-family:{serif};font-size:44px;line-height:1.15;color:{T};">¿Aún no has gastado<br><em style="color:{G};">tus Bons Consum?</em></p>
          <p style="margin:20px 0 0;font-family:{sans};font-size:17px;line-height:1.7;color:{S};">Todavía estás a tiempo de usarlos en <strong style="color:{T};">Chakra</strong>, <strong style="color:{T};">Espai Pilates</strong> o <strong style="color:{T};">Espai Vital</strong>. No dejes que se pierdan.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td align="center" bgcolor="{CR}" style="background:{CR};border:1px solid {R};padding:18px 44px 20px;">
            <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{R};">Último día</p>
            <p class="day" style="margin:4px 0 0;font-family:{serif};font-size:110px;line-height:1;color:{R};">10</p>
            <p style="margin:6px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{T};">de diciembre</p>
          </td></tr></table>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td>{btn('Reservar con mis bonos', WA_BONS_REC)}</td></tr></table>
        </td></tr>

        <!-- Ideas -->
        <tr><td class="px" align="center" style="padding:46px 44px 22px;background:{CR};">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Ideas para gastarlos</p>
        </td></tr>
        {ideas}

        <!-- Recordatorio reglas -->
        <tr><td class="px" style="padding:24px 40px 0;background:{CR};">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" bgcolor="{CR2}" style="background:{CR2};padding:28px 26px;">
              <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Recuerda</p>
              <p style="margin:12px 0 0;font-family:{sans};font-size:15px;line-height:1.75;color:{T};">Cada bono de <strong>25&nbsp;€</strong> se usa en compras de <strong>50&nbsp;€</strong> o más.<br>Puedes juntar <strong>varios bonos</strong> en una misma compra.</p>
              <p style="margin:12px 0 0;font-family:{sans};font-size:13px;color:{S};">Condiciones en <a href="{BONS_WEB}" style="color:{S};">bonsconsum.benissa.com</a></p>
            </td>
          </tr></table>
        </td></tr>

        <tr><td class="px" align="center" style="padding:40px 48px 48px;background:{CR};">
          <p style="margin:0 0 24px;font-family:{serif};font-style:italic;font-size:21px;line-height:1.5;color:{T};">Escríbenos y te ayudamos<br>a elegir en un minuto.</p>
          {btn('Reservar con mis bonos', WA_BONS_REC)}
          <p style="margin:14px 0 0;font-family:{sans};font-size:14px;color:{S};">WhatsApp <a href="{WA_BONS_REC}" style="color:{T};font-weight:bold;text-decoration:none;">648 79 59 83</a></p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};border-top:1px solid {LN};">
          <strong style="color:{T};">Chakra Wellness Center · Espai Pilates Reformer · Espai Vital</strong><br>
          C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="tel:+34633388152" style="color:{S};">+34 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Clase Essential gratis (paleta crema, ES y EN) ----------
WA_CHAKRA = 'https://wa.me/34633388152?text='
ESSENTIAL_TXT = {
    'es': dict(
        lang='es', wa='Hola, vengo del mail y quiero mi clase gratis 😊',
        title='Tu clase Essential gratis en Espai Pilates Reformer',
        pre='Te regalamos una clase Essential de Pilates Reformer. Escríbenos por WhatsApp y reserva tu plaza.',
        archive='¿No ves bien este email?', archive_link='Ábrelo en el navegador',
        kicker='Un regalo para ti', h1='Tu clase <em style="color:{VT};">Essential</em>', free='GRATIS',
        intro='Ven a probar nuestra clase <strong style="color:{T};">Essential</strong> sin pagar nada. Descubre cómo te sientes después de una sesión en el Reformer.',
        cta='Quiero mi clase gratis', ben_title='Lo que te llevas',
        ben=[('💪', 'Más fuerza<br>y tono'), ('🧘', 'Mejor postura<br>y flexibilidad'), ('🌿', 'Energía y<br>bienestar')],
        steps_title='Reservar es muy fácil',
        steps=[('Pulsa «Quiero mi clase gratis»', 'Te llevamos directamente a nuestro WhatsApp.'),
               ('Envíanos el mensaje', '"Vengo del mail y quiero mi clase gratis".'),
               ('Elige tu día y hora', 'Te reservamos tu clase Essential y ¡a disfrutar!')],
        closing='Esta clase corre de nuestra cuenta.<br>Solo tienes que escribirnos.',
        where='📍 Espai Pilates Reformer · C/ Calpe 5, Benissa · junto a Espai Vital',
        legal='Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.',
        update='Actualizar mis datos', unsub='Darme de baja', addr='C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)'),
    'en': dict(
        lang='en', wa="Hi, I'm coming from the email and I'd like my free class 😊",
        title='Your free Essential class at Espai Pilates Reformer',
        pre="We're giving you a free Essential Pilates Reformer class. Message us on WhatsApp to book your spot.",
        archive="Can't see this email properly?", archive_link='Open it in your browser',
        kicker='A gift for you', h1='Your <em style="color:{VT};">Essential</em> class', free='FREE',
        intro='Come and try our <strong style="color:{T};">Essential</strong> class at no cost. Discover how you feel after a session on the Reformer.',
        cta='I want my free class', ben_title='What you get',
        ben=[('💪', 'More strength<br>and tone'), ('🧘', 'Better posture<br>and flexibility'), ('🌿', 'Energy and<br>wellbeing')],
        steps_title='Booking is easy',
        steps=[('Tap "I want my free class"', 'It takes you straight to our WhatsApp.'),
               ('Send us the message', '"I\'m coming from the email and I\'d like my free class".'),
               ('Choose your day and time', "We'll book your Essential class. Enjoy!")],
        closing="This class is on us.<br>All you need to do is message us.",
        where='📍 Espai Pilates Reformer · C/ Calpe 5, Benissa · next to Espai Vital',
        legal="You're receiving this email because you're a client or agreed to receive news from our centre.",
        update='Update my details', unsub='Unsubscribe', addr='C/ Benidoleig 31, ground floor · 03720 Benissa (Alicante), Spain'),
}


def email_clase_essential(lang='es'):
    """Invita a una clase Essential gratis de Pilates Reformer; reserva por WhatsApp (633 38 81 52)."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; V = '#7db7a3'; VT = '#4f8a76'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    x = ESSENTIAL_TXT[lang]
    url = WA_CHAKRA + quote(x['wa'])
    h1 = x['h1'].replace('{VT}', VT)
    intro = x['intro'].replace('{T}', T)
    def btn(texto, href, fondo=V, color='#ffffff'):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{href}" style="display:inline-block;padding:17px 36px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    pasos = ''.join(
        f'<tr><td width="46" valign="top" style="padding:14px 0;">'
        f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td width="32" height="32" align="center" bgcolor="{V}" style="background:{V};border-radius:16px;font-family:{sans};font-size:14px;font-weight:bold;color:#ffffff;">{n}</td></tr></table></td>'
        f'<td valign="top" style="padding:14px 0;border-bottom:1px solid {LN};font-family:{sans};">'
        f'<strong style="font-size:15px;color:{T};">{t}</strong><br>'
        f'<span style="font-size:14px;line-height:1.6;color:{S};">{d}</span></td></tr>'
        for n, (t, d) in enumerate(x['steps'], 1))
    beneficios = ''.join(
        f'<td class="col" width="33%" align="center" valign="top" style="padding:0 8px;font-family:{sans};">'
        f'<p style="margin:0;font-size:26px;">{i}</p>'
        f'<p style="margin:8px 0 0;font-size:14px;line-height:1.5;color:{T};">{t}</p></td>'
        for i, t in x['ben'])
    return f"""<!doctype html>
<html lang="{x['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>{x['title']}</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .big {{ font-size: 40px !important; }}
      .huge {{ font-size: 60px !important; }}
      .col {{ display: block !important; width: 100% !important; box-sizing: border-box; padding:0 0 18px !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">{x['pre']}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">{x['archive']} <a href="*|ARCHIVE|*" style="color:{S};">{x['archive_link']}</a></td></tr>

        <tr><td align="center" style="padding:34px 12px 30px;background:#ffffff;">
          <img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="220" height="94" alt="Espai Pilates Reformer" style="display:block;border:0;width:220px;height:94px;margin:0 auto;">
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:52px 44px 50px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{VT};">{x['kicker']}</p>
          <p class="big" style="margin:18px 0 0;font-family:{serif};font-size:46px;line-height:1.15;color:{T};">{h1}</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:24px auto 0;"><tr><td align="center" bgcolor="{CR}" style="background:{CR};border:1px solid {V};padding:18px 46px 20px;">
            <p class="huge" style="margin:0;font-family:{serif};font-size:72px;line-height:1;color:{VT};">{x['free']}</p>
            <p style="margin:8px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{T};">Pilates Reformer</p>
          </td></tr></table>
          <p style="margin:24px 0 0;font-family:{sans};font-size:17px;line-height:1.7;color:{S};">{intro}</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td>{btn(x['cta'], url)}</td></tr></table>
        </td></tr>

        <!-- Beneficios -->
        <tr><td class="px" style="padding:44px 36px 8px;background:{CR};">
          <p style="margin:0 0 22px;text-align:center;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{VT};">{x['ben_title']}</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{beneficios}</tr></table>
        </td></tr>

        <!-- Cómo reservar -->
        <tr><td class="px" style="padding:30px 56px 10px;background:{CR};">
          <p style="margin:0 0 4px;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{VT};">{x['steps_title']}</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{pasos}</table>
        </td></tr>

        <tr><td class="px" align="center" style="padding:40px 48px 48px;background:{CR};">
          <p style="margin:0 0 24px;font-family:{serif};font-style:italic;font-size:21px;line-height:1.5;color:{T};">{x['closing']}</p>
          {btn(x['cta'], url)}
          <p style="margin:14px 0 0;font-family:{sans};font-size:14px;color:{S};">WhatsApp <a href="{url}" style="color:{T};font-weight:bold;text-decoration:none;">633 38 81 52</a></p>
        </td></tr>

        <tr><td align="center" bgcolor="{CR2}" style="background:{CR2};padding:24px 24px;">
          <p style="margin:0;font-family:{sans};font-size:13px;line-height:1.7;color:{T};">{x['where']}</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};">
          <strong style="color:{T};">Espai Pilates Reformer · by Espai Vital</strong><br>
          Clínica Espai Vital SLP · {x['addr']}<br>
          <a href="{url}" style="color:{S};">WhatsApp 633 38 81 52</a> · <a href="mailto:info@espaivitalbenissa.com" style="color:{S};">info@espaivitalbenissa.com</a><br><br>
          {x['legal']}<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">{x['update']}</a> · <a href="*|UNSUB|*" style="color:{S};">{x['unsub']}</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Navidad: regálate salud y paz (mail conjunto Chakra + Espai Vital, paleta crema) ----------
WA_NAV_CHAKRA = 'https://wa.me/34633388152?text=' + quote('Hola, vengo del mail y quiero regalarme un momento en Chakra estas Navidades 😊')
WA_NAV_ESPAI = 'https://wa.me/34648795983?text=' + quote('Hola, vengo del mail y quiero regalarme un momento en Espai Vital estas Navidades 😊')


def email_navidad():
    """Navidad 2026: regálate salud y paz. Un mail conjunto para Chakra y Espai Vital."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; G = '#b8955a'; GT = '#8c6c38'; B = '#5fa8d3'; BT = '#2f6f99'; R = '#a8322d'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo, color='#ffffff'):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{url}" style="display:inline-block;padding:15px 28px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def centro(logo, w, h, alt, color, titulo, ideas, cta, url):
        lis = ''.join(f'<tr><td style="padding:8px 0;border-bottom:1px solid {LN};font-family:{sans};font-size:15px;color:{T};"><span style="color:{color};">●</span>&nbsp;&nbsp;{x}</td></tr>' for x in ideas)
        return (f'<tr><td class="px" style="padding:0 40px 18px;background:{CR};">'
                f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td align="center" bgcolor="#ffffff" style="background:#ffffff;border:1px solid {LN};border-top:3px solid {color};padding:28px 26px 30px;">'
                f'<img src="{logo}" width="{w}" height="{h}" alt="{alt}" style="display:block;border:0;width:{w}px;height:{h}px;margin:0 auto;">'
                f'<p style="margin:14px 0 12px;font-family:{serif};font-size:21px;color:{T};">{titulo}</p>'
                f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="text-align:left;margin-bottom:22px;">{lis}</table>'
                f'{btn(cta, url, color)}</td></tr></table></td></tr>')
    chakra = centro(BASE + '/facial-luminus/media/logo-chakra.png', 70, 79, 'Chakra Wellness Center', G,
                    'Chakra Wellness Center',
                    ['Un facial para llegar radiante a las fiestas', 'Un head spa o un ritual relajante', 'Un momento solo para ti'],
                    'Reservar en Chakra', WA_NAV_CHAKRA)
    espai = centro(BASE + '/campanas-octubre/media/logo-espai-vital.png', 190, 62, 'Espai Vital', B,
                   'Espai Vital',
                   ['Fisioterapia para soltar tensiones', 'Tratamientos de estética para lucir radiante'],
                   'Reservar en Espai Vital', WA_NAV_ESPAI)
    pilates = centro(BASE + '/campanas-octubre/media/logo-espai-pilates.png', 190, 81, 'Espai Pilates Reformer', '#7db7a3',
                     'Espai Pilates Reformer · <strong style="color:#4f8a76;">tu primera clase, gratis</strong>',
                     ['Prueba el Reformer sin pagar nada', 'Muévete, gana fuerza y empieza el año en forma'],
                     'Quiero mi clase gratis', BASE + '/pilates-clase-gratis/?utm_source=email-navidad')
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Estas Navidades, regálate salud y paz</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .big {{ font-size: 40px !important; }}
      .logo-v {{ width: 92px !important; height: auto !important; }}
      .logo-c {{ width: 46px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Entre compras, comidas y prisas, reserva un momento para cuidarte. Y en Espai Pilates, tu primera clase es gratis.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:30px 12px 26px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 14px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="64" height="72" alt="Chakra Wellness Center" class="logo-c" style="display:block;border:0;width:64px;height:72px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 14px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="140" height="60" alt="Espai Pilates Reformer" class="logo-v" style="display:block;border:0;width:140px;height:60px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 14px;"><img src="{BASE}/campanas-octubre/media/logo-espai-vital.png" width="150" height="49" alt="Espai Vital" class="logo-v" style="display:block;border:0;width:150px;height:49px;"></td>
          </tr></table>
        </td></tr>

        <tr><td align="center" bgcolor="{R}" style="background:{R};padding:12px 24px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:#ffffff;">✦ Felices fiestas ✦</p>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:56px 44px 52px;">
          <p style="margin:0;font-size:30px;line-height:1;">🎄</p>
          <p style="margin:18px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GT};">Estas Navidades</p>
          <p class="big" style="margin:14px 0 0;font-family:{serif};font-size:48px;line-height:1.1;color:{T};">Regálate<br><em style="color:{GT};">salud y paz</em></p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:28px auto 0;"><tr><td width="64" style="border-top:1px solid {G};font-size:0;line-height:0;">&nbsp;</td></tr></table>
          <p style="margin:26px 0 0;font-family:{sans};font-size:17px;line-height:1.75;color:{S};">Diciembre va deprisa: compras, comidas, prisas… Este año, el mejor regalo es <strong style="color:{T};">cuidarte</strong> y llegar a las fiestas sintiéndote bien.</p>
        </td></tr>

        <tr><td class="px" align="center" style="padding:46px 44px 22px;background:{CR};">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Elige tu momento</p>
        </td></tr>
        {chakra}
        {pilates}
        {espai}

        <tr><td align="center" bgcolor="{CR2}" style="background:{CR2};padding:36px 24px;">
          <p style="margin:0;font-family:{serif};font-style:italic;font-size:22px;color:{T};">Gracias por confiar en nosotros este año.</p>
          <p style="margin:8px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Felices fiestas y feliz 2027</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};">
          <strong style="color:{T};">Chakra Wellness Center · Espai Pilates Reformer · Espai Vital</strong><br>
          Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          Chakra: <a href="{WA_NAV_CHAKRA}" style="color:{S};">WhatsApp 633 38 81 52</a> · Espai Vital: <a href="{WA_NAV_ESPAI}" style="color:{S};">WhatsApp 648 79 59 83</a><br>
          Espai Pilates Reformer: <a href="https://wa.me/34623701270" style="color:{S};">WhatsApp 623 70 12 70</a> · C/ Calpe 5, Benissa<br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Navidad: packs de cremas para regalar en Chakra (paleta crema) ----------
WA_PACKS = 'https://wa.me/34633388152?text=' + quote('Hola, vengo del mail y quiero información de los packs de cremas para regalar 🎁')
WA_LUMINUS_REGALO = 'https://wa.me/34633388152?text=' + quote('Hola, vengo del mail y quiero regalar un LUMINUS 🎁')


def email_packs_cremas():
    """Packs de cremas al mejor precio para regalar en Navidad, en Chakra."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; G = '#b8955a'; GT = '#8c6c38'; R = '#a8322d'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, fondo=T, color=CR):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{WA_PACKS}" style="display:inline-block;padding:17px 34px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def motivo(icono, titulo, texto):
        return (f'<td class="col" width="33%" align="center" valign="top" style="padding:0 8px;font-family:{sans};">'
                f'<p style="margin:0;font-size:28px;">{icono}</p>'
                f'<p style="margin:10px 0 4px;font-family:{serif};font-size:18px;color:{T};">{titulo}</p>'
                f'<p style="margin:0;font-size:13px;line-height:1.55;color:{S};">{texto}</p></td>')
    def paso(n, titulo, texto):
        return (f'<tr><td width="46" valign="top" style="padding:14px 0;">'
                f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td width="32" height="32" align="center" bgcolor="{G}" style="background:{G};border-radius:16px;font-family:{sans};font-size:14px;font-weight:bold;color:#ffffff;">{n}</td></tr></table></td>'
                f'<td valign="top" style="padding:14px 0;border-bottom:1px solid {LN};font-family:{sans};">'
                f'<strong style="font-size:15px;color:{T};">{titulo}</strong><br>'
                f'<span style="font-size:14px;line-height:1.6;color:{S};">{texto}</span></td></tr>')
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Packs de cremas para regalar esta Navidad · Chakra</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .big {{ font-size: 40px !important; }}
      .col {{ display: block !important; width: 100% !important; box-sizing: border-box; padding: 0 0 22px !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Se acerca la Navidad: packs de cremas al mejor precio y el facial LUMINUS, listos para regalar.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:32px 12px 28px;background:#ffffff;">
          <img src="{BASE}/facial-luminus/media/logo-chakra.png" width="96" height="108" alt="Chakra Wellness Center by Espai Vital" style="display:block;border:0;width:96px;height:108px;margin:0 auto;">
        </td></tr>

        <tr><td align="center" bgcolor="{R}" style="background:{R};padding:12px 24px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#ffffff;">🎁 Ideas de regalo · Navidad</p>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:54px 44px 52px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{GT};">Se acerca la Navidad</p>
          <p class="big" style="margin:16px 0 0;font-family:{serif};font-size:46px;line-height:1.12;color:{T};">Regala <em style="color:{GT};">cuidado</em><br>esta Navidad</p>
          <p style="margin:22px 0 0;font-family:{sans};font-size:17px;line-height:1.75;color:{S};">En Chakra tenemos <strong style="color:{T};">packs de cremas al mejor precio</strong>, pensados para regalar a quien más quieres… o para darte un capricho.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td align="center" bgcolor="{CR}" style="background:{CR};border:1px solid {G};padding:16px 34px;">
            <p style="margin:0;font-family:{serif};font-size:24px;color:{T};">Packs de cremas</p>
            <p style="margin:4px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{R};">Al mejor precio</p>
          </td></tr></table>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td>{btn('Quiero mi pack')}</td></tr></table>
        </td></tr>

        <!-- Por qué -->
        <tr><td class="px" style="padding:46px 36px 16px;background:{CR};">
          <p style="margin:0 0 24px;text-align:center;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">El regalo perfecto</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            {motivo('💝', 'Siempre acierta', 'Un regalo útil que se disfruta cada día.')}
            {motivo('✨', 'Cuidado de verdad', 'Cremas que recomendamos en el centro.')}
            {motivo('🎄', 'Mejor precio', 'Packs pensados para estas fiestas.')}
          </tr></table>
        </td></tr>

        <!-- Cómo -->
        <tr><td class="px" style="padding:26px 56px 10px;background:{CR};">
          <p style="margin:0 0 4px;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{GT};">Consigue el tuyo</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
            {paso('1', 'Escríbenos por WhatsApp', 'Te contamos qué packs tenemos y para quién es cada uno.')}
            {paso('2', 'Elige tu pack', 'Te ayudamos a acertar con el regalo.')}
            {paso('3', 'Recógelo en Chakra', 'C/ Benidoleig 31, Benissa.')}
          </table>
        </td></tr>

        <!-- LUMINUS -->
        <tr><td style="padding:40px 0 0;background:{CR};">
          <a href="{WA_LUMINUS_REGALO}" style="text-decoration:none;"><img src="{BASE}/facial-luminus/media/email-mascarilla.jpg" width="600" alt="Tratamiento facial LUMINUS" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a>
        </td></tr>
        <tr><td class="px" align="center" bgcolor="#3b3631" style="background:#3b3631;padding:42px 56px 46px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#e2c58a;">Sigue disponible · Perfecto para regalar</p>
          <p class="big" style="margin:14px 0 0;font-family:{serif};font-size:46px;line-height:1;letter-spacing:8px;color:#ffffff;">LUMINUS</p>
          <p style="margin:10px 0 0;font-family:{serif};font-style:italic;font-size:18px;color:#d8d2c6;">Nuestro ritual facial de 75 minutos</p>
          <p style="margin:18px 0 8px;font-family:{sans};font-size:15px;line-height:1.7;color:#d8d2c6;">Luz, frescura y vitalidad para la piel. Un regalo que se nota.</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="text-align:left;margin:10px 0 28px;"><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Diagnóstico facial con escáner</td></tr><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Limpieza coreana y Lemon Gommage</td></tr><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Masaje lifting Kobido</td></tr><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Vitamina C liposomada</td></tr><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Oxígeno Repair + ultrasonidos</td></tr><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Mascarilla despigmentante</td></tr><tr><td style="padding:8px 0;border-bottom:1px solid #e3d5bd;font-family:{sans};font-size:15px;color:#ffffff;"><span style="color:{G};">—</span>&nbsp;&nbsp;Masaje de manos</td></tr></table>
          {btn('Quiero regalar un Luminus', G, '#ffffff').replace(WA_PACKS, WA_LUMINUS_REGALO)}
        </td></tr>

        <tr><td class="px" align="center" style="padding:38px 48px 48px;background:{CR};">
          <p style="margin:0 0 24px;font-family:{serif};font-style:italic;font-size:21px;line-height:1.5;color:{T};">No lo dejes para el último día:<br>reserva tu pack con tiempo.</p>
          {btn('Quiero mi pack', G, '#ffffff')}
          <p style="margin:14px 0 0;font-family:{sans};font-size:14px;color:{S};">WhatsApp <a href="{WA_PACKS}" style="color:{T};font-weight:bold;text-decoration:none;">633 38 81 52</a></p>
        </td></tr>

        <tr><td align="center" bgcolor="{CR2}" style="background:{CR2};padding:32px 24px;">
          <p style="margin:0;font-family:{serif};font-style:italic;font-size:21px;color:{T};">Felices fiestas</p>
          <p style="margin:8px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Chakra Wellness Center</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};">
          <strong style="color:{T};">Chakra Wellness Center by Espai Vital</strong><br>
          Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="{WA_PACKS}" style="color:{S};">WhatsApp 633 38 81 52</a> · <a href="mailto:info@chakracenterbenissa.com" style="color:{S};">info@chakracenterbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Pilates: empieza en Navidad o en enero con una clase gratis (paleta crema) ----------
LANDING_PILATES = BASE + '/pilates-clase-gratis/?utm_source=email-enero'
WA_PILATES = 'https://wa.me/34623701270?text=' + quote('Hola, vengo del mail y quiero mi clase gratis de Pilates 😊')


def email_pilates_enero():
    """Empieza estas Navidades o en enero: clase de prueba gratis en Espai Pilates Reformer."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; V = '#7db7a3'; VT = '#4f8a76'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, fondo=V, color='#ffffff'):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{LANDING_PILATES}" style="display:inline-block;padding:17px 36px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def ben(icono, texto):
        return (f'<td class="col" width="33%" align="center" valign="top" style="padding:0 8px;font-family:{sans};">'
                f'<p style="margin:0;font-size:26px;">{icono}</p>'
                f'<p style="margin:8px 0 0;font-size:14px;line-height:1.5;color:{T};">{texto}</p></td>')
    def resena(texto, autor):
        return (f'<tr><td style="padding:0 0 14px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td bgcolor="#ffffff" style="background:#ffffff;border:1px solid {LN};border-radius:12px;padding:22px 22px 18px;">'
                f'<p style="margin:0;font-size:14px;letter-spacing:2px;color:#e0a92e;">★★★★★</p>'
                f'<p style="margin:8px 0 10px;font-family:{serif};font-size:17px;line-height:1.5;color:{T};">“{texto}”</p>'
                f'<p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:2px;text-transform:uppercase;color:{VT};">{autor} · reseña en Google</p>'
                f'</td></tr></table></td></tr>')
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Empieza ya: tu clase de Pilates Reformer gratis</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 24px !important; padding-right: 24px !important; }}
      .big {{ font-size: 40px !important; }}
      .col {{ display: block !important; width: 100% !important; box-sizing: border-box; padding: 0 0 18px !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Empieza estas Navidades o en enero: prueba Pilates Reformer con una clase gratis.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:32px 12px 28px;background:#ffffff;">
          <img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="220" height="94" alt="Espai Pilates Reformer" style="display:block;border:0;width:220px;height:94px;margin:0 auto;">
        </td></tr>

        <tr><td align="center" bgcolor="{VT}" style="background:{VT};padding:12px 24px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:#ffffff;">Navidad · Año nuevo</p>
        </td></tr>

        <!-- Hero -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:54px 44px 52px;">
          <p style="margin:0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:6px;text-transform:uppercase;color:{VT};">¿Este año sí?</p>
          <p class="big" style="margin:16px 0 0;font-family:{serif};font-size:46px;line-height:1.12;color:{T};">Empieza estas Navidades<br><em style="color:{VT};">o en enero</em></p>
          <p style="margin:22px 0 0;font-family:{sans};font-size:17px;line-height:1.75;color:{S};">No esperes a que pasen las fiestas para cuidarte. Ven a probar <strong style="color:{T};">Pilates Reformer</strong> y decide después.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:28px auto 0;"><tr><td align="center" bgcolor="{CR}" style="background:{CR};border:1px solid {V};padding:16px 44px 18px;">
            <p style="margin:0;font-family:{serif};font-size:58px;line-height:1;color:{VT};">GRATIS</p>
            <p style="margin:8px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:4px;text-transform:uppercase;color:{T};">Tu primera clase</p>
          </td></tr></table>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:30px auto 0;"><tr><td>{btn('Quiero mi clase gratis')}</td></tr></table>
        </td></tr>

        <!-- Beneficios -->
        <tr><td class="px" style="padding:44px 36px 10px;background:{CR};">
          <p style="margin:0 0 22px;text-align:center;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{VT};">Empieza el año sintiéndote bien</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            {ben('💪', 'Más fuerza<br>y tono')}
            {ben('🧘', 'Mejor postura<br>y flexibilidad')}
            {ben('🌿', 'Sin impacto<br>en tus articulaciones')}
          </tr></table>
        </td></tr>

        <!-- Reseñas -->
        <tr><td class="px" style="padding:30px 40px 10px;background:{CR};">
          <p style="margin:0 0 16px;text-align:center;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{VT};">Lo que dicen nuestras alumnas</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
            {resena('Reformer Pilates es una experiencia que engancha desde la primera clase. Lo que más me gusta es que trabajas fuerza, y flexibilidad, sin el impacto agresivo de otros entrenamientos.', 'Sofi')}
            {resena('En mi caso tengo una hernia discal y están todo el tiempo pendientes de modificar los ejercicios para no lesionarme. Y el trabajo muscular se nota. Es brutal!', 'Sandra Milena H.')}
          </table>
        </td></tr>

        <tr><td class="px" align="center" style="padding:32px 48px 48px;background:{CR};">
          <p style="margin:0 0 24px;font-family:{serif};font-style:italic;font-size:21px;line-height:1.5;color:{T};">Déjanos tus datos y te escribimos<br>para elegir día y hora.</p>
          {btn('Reservar mi clase gratis', T, CR)}
          <p style="margin:14px 0 0;font-family:{sans};font-size:14px;color:{S};">¿Prefieres escribirnos? <a href="{WA_PILATES}" style="color:{T};font-weight:bold;text-decoration:none;">WhatsApp 623 70 12 70</a></p>
        </td></tr>

        <tr><td align="center" bgcolor="{CR2}" style="background:{CR2};padding:24px 24px;">
          <p style="margin:0;font-family:{sans};font-size:13px;line-height:1.7;color:{T};">📍 Espai Pilates Reformer · C/ Calpe 5, Benissa · junto a Espai Vital</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};">
          <strong style="color:{T};">Espai Pilates Reformer · by Espai Vital</strong><br>
          Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          <a href="{WA_PILATES}" style="color:{S};">WhatsApp 623 70 12 70</a> · <a href="mailto:info@espaivitalbenissa.com" style="color:{S};">info@espaivitalbenissa.com</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Versiones en inglés (packs de cremas y Pilates enero) ----------
def traducir(html, pares):
    """Sustituye cada texto en español por su versión en inglés; falla si alguno no aparece."""
    for es, en in pares:
        assert es in html, 'No encontrado: ' + es
        html = html.replace(es, en)
    return html.replace('<html lang="es">', '<html lang="en">')


COMUNES_EN = [
    ('¿No ves bien este email?', 'Can’t see this email properly?'),
    ('Ábrelo en el navegador', 'Open it in your browser'),
    ('Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.',
     'You’re receiving this email because you’re a client or agreed to receive news from our centre.'),
    ('Actualizar mis datos', 'Update my details'),
    ('Darme de baja', 'Unsubscribe'),
    ('C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)', 'C/ Benidoleig 31, ground floor · 03720 Benissa (Alicante), Spain'),
]


def email_packs_cremas_en():
    wa_packs = 'https://wa.me/34633388152?text=' + quote("Hi, I'm coming from the email and I'd like information about the gift skincare packs 🎁")
    wa_lum = 'https://wa.me/34633388152?text=' + quote("Hi, I'm coming from the email and I'd like to give a LUMINUS as a gift 🎁")
    return traducir(email_packs_cremas(), [
        (WA_LUMINUS_REGALO, wa_lum), (WA_PACKS, wa_packs),
        ('<title>Packs de cremas para regalar esta Navidad · Chakra</title>', '<title>Skincare gift packs this Christmas · Chakra</title>'),
        ('Se acerca la Navidad: packs de cremas al mejor precio y el facial LUMINUS, listos para regalar.',
         'Christmas is coming: skincare packs at the best price and the LUMINUS facial, ready to give.'),
        ('🎁 Ideas de regalo · Navidad', '🎁 Gift ideas · Christmas'),
        ('>Se acerca la Navidad<', '>Christmas is coming<'),
        ('Regala <em', 'Give the gift of <em'),
        ('>cuidado</em><br>esta Navidad', '>self-care</em><br>this Christmas'),
        ('En Chakra tenemos <strong', 'At Chakra we have <strong'),
        ('>packs de cremas al mejor precio</strong>, pensados para regalar a quien más quieres… o para darte un capricho.',
         '>skincare packs at the best price</strong>, perfect for someone you love… or as a treat for yourself.'),
        ('>Packs de cremas<', '>Skincare packs<'),
        ('>Al mejor precio<', '>At the best price<'),
        ('>Quiero mi pack<', '>I want my pack<'),
        ('>El regalo perfecto<', '>The perfect gift<'),
        ('>Siempre acierta<', '>Always a hit<'),
        ('>Un regalo útil que se disfruta cada día.<', '>A useful gift to enjoy every day.<'),
        ('>Cuidado de verdad<', '>Real skincare<'),
        ('>Cremas que recomendamos en el centro.<', '>Products we recommend at the centre.<'),
        ('>Mejor precio<', '>Best price<'),
        ('>Packs pensados para estas fiestas.<', '>Packs put together for the festive season.<'),
        ('>Consigue el tuyo<', '>Get yours<'),
        ('>Escríbenos por WhatsApp<', '>Message us on WhatsApp<'),
        ('>Te contamos qué packs tenemos y para quién es cada uno.<', '>We’ll tell you which packs we have and who each one suits.<'),
        ('>Elige tu pack<', '>Choose your pack<'),
        ('>Te ayudamos a acertar con el regalo.<', '>We’ll help you pick the right gift.<'),
        ('>Recógelo en Chakra<', '>Collect it at Chakra<'),
        ('>Sigue disponible · Perfecto para regalar<', '>Still available · Perfect as a gift<'),
        ('alt="Tratamiento facial LUMINUS"', 'alt="LUMINUS facial treatment"'),
        ('>Nuestro ritual facial de 75 minutos<', '>Our 75-minute facial ritual<'),
        ('>Luz, frescura y vitalidad para la piel. Un regalo que se nota.<', '>Glow, freshness and vitality for the skin. A gift you can see.<'),
        ('Diagnóstico facial con escáner', 'Facial skin scan and diagnosis'),
        ('Limpieza coreana y Lemon Gommage', 'Korean cleanse and Lemon Gommage'),
        ('Masaje lifting Kobido', 'Kobido lifting massage'),
        ('Vitamina C liposomada', 'Liposomal vitamin C'),
        ('Oxígeno Repair + ultrasonidos', 'Oxygen Repair + ultrasound'),
        ('Mascarilla despigmentante', 'Brightening (anti-pigment) mask'),
        ('Masaje de manos', 'Hand massage'),
        ('>Quiero regalar un Luminus<', '>I want to gift a Luminus<'),
        ('No lo dejes para el último día:<br>reserva tu pack con tiempo.', 'Don’t leave it to the last minute:<br>reserve your pack in good time.'),
        ('>Felices fiestas<', '>Happy holidays<'),
    ] + COMUNES_EN)


def email_pilates_enero_en():
    wa = 'https://wa.me/34623701270?text=' + quote("Hi, I'm coming from the email and I'd like my free Pilates class 😊")
    return traducir(email_pilates_enero(), [
        (LANDING_PILATES, wa), (WA_PILATES, wa),
        ('<title>Empieza ya: tu clase de Pilates Reformer gratis</title>', '<title>Start now: your free Pilates Reformer class</title>'),
        ('Empieza estas Navidades o en enero: prueba Pilates Reformer con una clase gratis.',
         'Start this Christmas or in January: try Pilates Reformer with a free class.'),
        ('>Navidad · Año nuevo<', '>Christmas · New Year<'),
        ('>¿Este año sí?<', '>This is the year<'),
        ('>Empieza estas Navidades<br><em', '>Start this Christmas<br><em'),
        ('>o en enero</em>', '>or in January</em>'),
        ('No esperes a que pasen las fiestas para cuidarte. Ven a probar <strong', 'Don’t wait until the holidays are over to look after yourself. Come and try <strong'),
        ('</strong> y decide después.', '</strong> and decide afterwards.'),
        ('>GRATIS<', '>FREE<'),
        ('>Tu primera clase<', '>Your first class<'),
        ('>Quiero mi clase gratis<', '>I want my free class<'),
        ('>Empieza el año sintiéndote bien<', '>Start the year feeling good<'),
        ('Más fuerza<br>y tono', 'More strength<br>and tone'),
        ('Mejor postura<br>y flexibilidad', 'Better posture<br>and flexibility'),
        ('Sin impacto<br>en tus articulaciones', 'Low impact<br>on your joints'),
        ('>Lo que dicen nuestras alumnas<', '>What our students say<'),
        ('“Reformer Pilates es una experiencia que engancha desde la primera clase. Lo que más me gusta es que trabajas fuerza, y flexibilidad, sin el impacto agresivo de otros entrenamientos.”',
         '“Reformer Pilates is an experience that hooks you from the very first class. What I like most is that you work on strength and flexibility without the harsh impact of other workouts.”'),
        ('“En mi caso tengo una hernia discal y están todo el tiempo pendientes de modificar los ejercicios para no lesionarme. Y el trabajo muscular se nota. Es brutal!”',
         '“In my case I have a herniated disc, and they’re always adapting the exercises so I don’t get injured. And you really notice the muscle work. It’s amazing!”'),
        ('Sofi · reseña en Google', 'Sofi · Google review, translated from Spanish'),
        ('Sandra Milena H. · reseña en Google', 'Sandra Milena H. · Google review, translated from Spanish'),
        ('Déjanos tus datos y te escribimos<br>para elegir día y hora.', 'Message us on WhatsApp<br>and we’ll find a day and time.'),
        ('>Reservar mi clase gratis<', '>Book my free class<'),
        ('¿Prefieres escribirnos? <a', 'Any questions? <a'),
        ('· junto a Espai Vital', '· next to Espai Vital'),
    ] + COMUNES_EN)


# ---------- Navidad: horario de fiestas, sorteo en Instagram y packs (mail conjunto, paleta crema) ----------
# Cambiar por el enlace de la publicación del sorteo (o del perfil de Instagram)
SORTEO_URL = 'https://www.instagram.com/p/DhAUyG_Ok7P/'
WA_PACKS_NAV = 'https://wa.me/34633388152?text=' + quote('Hola, vengo del mail y quiero un pack de Navidad 🎁')
WA_ESPAI_NAV = 'https://wa.me/34648795983?text=' + quote('Hola, vengo del mail y quiero pedir cita en Espai Vital 😊')


def email_navidad_horario():
    """Horario de Navidad (Chakra y Pilates cerrados del 24 al 1, Espai Vital abierto), sorteo y packs."""
    BG = '#efe6d6'; CR = '#f8f2e7'; CR2 = '#efe4d0'; LN = '#e3d5bd'
    T = '#3b3631'; S = '#7a7066'; G = '#b8955a'; GT = '#8c6c38'; R = '#a8322d'
    V = '#7db7a3'; B = '#5fa8d3'; BT = '#2f6f99'
    serif = "Georgia,'Times New Roman',serif"
    sans = "'Helvetica Neue',Helvetica,Arial,sans-serif"
    def btn(texto, url, fondo, color='#ffffff'):
        return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td align="center" bgcolor="{fondo}" style="background:{fondo};border-radius:40px;"><a href="{url}" style="display:inline-block;padding:16px 32px;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{color};text-decoration:none;">{texto}</a></td></tr></table>'
    def centro(logo, w, h, alt, color, estado, estado_color, fondo):
        return (f'<td class="col" width="33%" align="center" valign="top" style="padding:0 5px;">'
                f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td align="center" bgcolor="{fondo}" style="background:{fondo};border:1px solid {LN};border-top:3px solid {color};padding:18px 8px 16px;">'
                f'<img src="{logo}" width="{w}" height="{h}" alt="{alt}" style="display:block;border:0;width:{w}px;height:{h}px;margin:0 auto;">'
                f'<p style="margin:12px 0 0;font-family:{sans};font-size:12px;font-weight:bold;letter-spacing:3px;text-transform:uppercase;color:{estado_color};">{estado}</p>'
                f'</td></tr></table></td>')
    centros = (centro(BASE + '/facial-luminus/media/logo-chakra.png', 50, 56, 'Chakra Wellness Center', G, 'Cerrado', R, '#ffffff')
               + centro(BASE + '/campanas-octubre/media/logo-espai-pilates.png', 120, 51, 'Espai Pilates Reformer', V, 'Cerrado', R, '#ffffff')
               + centro(BASE + '/campanas-octubre/media/logo-espai-vital.png', 120, 39, 'Espai Vital', B, '✓ Abierto', BT, '#eef6fb'))
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>Feliz Navidad · Horario de fiestas, sorteo y packs</title>
  <style>
    body {{ margin: 0; padding: 0; background: {BG}; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 22px !important; padding-right: 22px !important; }}
      .big {{ font-size: 42px !important; }}
      .col {{ display: block !important; width: 100% !important; box-sizing: border-box; padding: 0 0 10px !important; }}
      .logo-v {{ width: 92px !important; height: auto !important; }}
      .logo-c {{ width: 46px !important; height: auto !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:{BG};">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">Del 24 de diciembre al 1 de enero, Chakra y Espai Pilates cierran y Espai Vital sigue abierto. Y además: sorteo en Instagram y packs de Navidad.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{BG};">
    <tr><td align="center" style="padding:24px 12px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:{CR};">

        <tr><td align="center" style="padding:0 0 10px;background:{BG};font-family:{sans};font-size:11px;color:{S};">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:{S};">Ábrelo en el navegador</a></td></tr>

        <tr><td align="center" style="padding:28px 12px 24px;background:#ffffff;">
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
            <td valign="middle" style="padding:0 14px;"><img src="{BASE}/facial-luminus/media/logo-chakra.png" width="64" height="72" alt="Chakra Wellness Center" class="logo-c" style="display:block;border:0;width:64px;height:72px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 14px;"><img src="{BASE}/campanas-octubre/media/logo-espai-pilates.png" width="140" height="60" alt="Espai Pilates Reformer" class="logo-v" style="display:block;border:0;width:140px;height:60px;"></td>
            <td valign="middle" style="border-left:1px solid {LN};padding:0 14px;"><img src="{BASE}/campanas-octubre/media/logo-espai-vital.png" width="150" height="49" alt="Espai Vital" class="logo-v" style="display:block;border:0;width:150px;height:49px;"></td>
          </tr></table>
        </td></tr>

        <!-- Feliz Navidad -->
        <tr><td class="px" align="center" bgcolor="{R}" style="background:{R};padding:46px 40px 44px;">
          <p style="margin:0;font-size:30px;line-height:1;">🎄</p>
          <p class="big" style="margin:16px 0 0;font-family:{serif};font-size:50px;line-height:1.1;color:#ffffff;"><em>¡Feliz Navidad!</em></p>
          <p style="margin:16px 0 0;font-family:{sans};font-size:16px;line-height:1.7;color:#f6dcd9;">Gracias por cuidarte con nosotros este año. Te contamos lo que tienes que saber para estas fiestas.</p>
        </td></tr>

        <!-- 1. Horario -->
        <tr><td class="px" align="center" bgcolor="{CR2}" style="background:{CR2};padding:44px 34px 40px;">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">Horario de fiestas</p>
          <p style="margin:12px 0 0;font-family:{serif};font-size:28px;line-height:1.3;color:{T};">Del <strong>24 de diciembre</strong><br>al <strong>1 de enero</strong></p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:26px 0 0;"><tr>{centros}</tr></table>
          <p style="margin:22px 0 0;font-family:{sans};font-size:15px;line-height:1.7;color:{S};"><strong style="color:{T};">Chakra</strong> y <strong style="color:{T};">Espai Pilates</strong> descansan esos días.<br><strong style="color:{BT};">Espai Vital sigue abierto</strong> para lo que necesites.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:24px auto 0;"><tr><td>{btn('Pedir cita en Espai Vital', WA_ESPAI_NAV, B)}</td></tr></table>
        </td></tr>

        <!-- 2. Sorteo -->
        <tr><td class="px" align="center" style="padding:46px 44px 44px;background:{CR};">
          <p style="margin:0;font-size:32px;line-height:1;">🎁</p>
          <p style="margin:14px 0 0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{R};">Sorteo activo</p>
          <p style="margin:12px 0 0;font-family:{serif};font-size:30px;line-height:1.25;color:{T};">¡Participa en nuestro<br><em style="color:{GT};">sorteo de Navidad</em>!</p>
          <p style="margin:16px 0 24px;font-family:{sans};font-size:15px;line-height:1.7;color:{S};">Lo tenemos en Instagram. Entra, mira cómo participar y mucha suerte.</p>
          {btn('Participar en Instagram', SORTEO_URL, T, CR)}
        </td></tr>

        <!-- 3. Packs -->
        <tr><td style="padding:0;background:{CR};"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid {LN};font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>
        <tr><td class="px" align="center" style="padding:44px 44px 48px;background:{CR};">
          <p style="margin:0;font-family:{sans};font-size:11px;font-weight:bold;letter-spacing:5px;text-transform:uppercase;color:{GT};">A la venta en Chakra</p>
          <p style="margin:12px 0 0;font-family:{serif};font-size:30px;line-height:1.25;color:{T};">Packs de Navidad<br><em style="color:{GT};">para regalar</em></p>
          <p style="margin:16px 0 0;font-family:{sans};font-size:15px;line-height:1.7;color:{S};">Packs de cremas al mejor precio y el facial <strong style="color:{T};">LUMINUS</strong>, el regalo perfecto para quien más quieres… o para ti.</p>
          <p style="margin:12px 0 24px;font-family:{sans};font-size:14px;font-weight:bold;color:{R};">Consíguelos antes del 24 de diciembre.</p>
          {btn('Quiero un pack', WA_PACKS_NAV, G)}
        </td></tr>

        <!-- Cierre -->
        <tr><td align="center" bgcolor="{CR2}" style="background:{CR2};padding:36px 24px;">
          <p style="margin:0;font-family:{serif};font-style:italic;font-size:23px;color:{T};">Felices fiestas y feliz 2027</p>
          <p style="margin:8px 0 0;font-family:{sans};font-size:12px;letter-spacing:2px;color:{S};">El equipo de Chakra, Espai Pilates y Espai Vital ♡</p>
        </td></tr>

        <tr><td align="center" style="padding:28px 24px 32px;font-family:{sans};font-size:12px;line-height:1.7;color:{S};background:{CR};">
          <strong style="color:{T};">Chakra Wellness Center · Espai Pilates Reformer · Espai Vital</strong><br>
          Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>
          Chakra: <a href="{WA_PACKS_NAV}" style="color:{S};">633 38 81 52</a> · Espai Vital: <a href="{WA_ESPAI_NAV}" style="color:{S};">648 79 59 83</a> · Pilates: <a href="https://wa.me/34623701270" style="color:{S};">623 70 12 70</a><br><br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:{S};">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:{S};">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


# ---------- Ofertas de enero: LUMINUS continúa (Chakra) y primera clase gratis (Pilates) ----------
WA_LUMINUS_ENERO = 'https://wa.me/34633388152?text=' + quote('Hola, vengo del mail y quiero reservar mi LUMINUS de enero 😊')



def _moderno(titulo, preheader, cuerpo, pie):
    """Esqueleto del estilo moderno: fondo hueso, tipografía grotesca en minúsculas y botones de contorno."""
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="x-apple-disable-message-reformatting">
  <title>{titulo}</title>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&family=Pinyon+Script&display=swap" rel="stylesheet">
  <style>
    body {{ margin: 0; padding: 0; background: #ece8e1; }}
    @media (max-width: 620px) {{
      .container {{ width: 100% !important; }}
      .px {{ padding-left: 22px !important; padding-right: 22px !important; }}
      .h1 {{ font-size: 40px !important; }}
      .col {{ display: block !important; width: 100% !important; box-sizing: border-box; }}
      .hide-m {{ display: none !important; }}
    }}
  </style>
</head>
<body style="margin:0;padding:0;background:#ece8e1;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;">{preheader}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#ece8e1;">
    <tr><td align="center" style="padding:20px 10px;">
      <table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#f7f5f1;">
        <tr><td align="center" style="padding:0 0 10px;background:#ece8e1;font-family:{JAK};font-size:11px;color:#8b8379;">¿No ves bien este email? <a href="*|ARCHIVE|*" style="color:#8b8379;">Ábrelo en el navegador</a></td></tr>
{cuerpo}
        <tr><td align="center" style="padding:30px 24px 34px;font-family:{JAK};font-size:11px;line-height:1.8;color:#8b8379;background:#f7f5f1;border-top:1px solid #e2ddd4;">
          {pie}<br>
          Recibes este email porque eres cliente o aceptaste recibir novedades de nuestro centro.<br>
          <a href="*|UPDATE_PROFILE|*" style="color:#8b8379;">Actualizar mis datos</a> · <a href="*|UNSUB|*" style="color:#8b8379;">Darme de baja</a>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>
"""


JAK = "'Plus Jakarta Sans','Helvetica Neue',Helvetica,Arial,sans-serif"
SCRIPT = "'Pinyon Script','Brush Script MT',cursive"


def _btn_linea(texto, url, color='#2b2722', fondo='transparent'):
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>'
            f'<td align="center" style="border:1px solid {color};border-radius:40px;background:{fondo};">'
            f'<a href="{url}" style="display:inline-block;padding:13px 34px;font-family:{JAK};font-size:13px;font-weight:600;color:{color};text-decoration:none;">{texto}</a>'
            f'</td></tr></table>')


def _nav(logo, w, h, alt, enlaces):
    links = ''.join(f'<a href="{u}" style="color:#2b2722;text-decoration:none;margin-left:16px;">{t}</a>' for t, u in enlaces)
    return (f'<tr><td class="px" style="padding:22px 30px;background:#f7f5f1;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td valign="middle"><img src="{logo}" width="{w}" height="{h}" alt="{alt}" style="display:block;border:0;width:{w}px;height:{h}px;"></td>'
            f'<td class="hide-m" align="right" valign="middle" style="font-family:{JAK};font-size:12px;font-weight:600;">{links}</td>'
            f'</tr></table></td></tr>')


def _ticker(texto, fondo, color):
    return (f'<tr><td align="center" bgcolor="{fondo}" style="background:{fondo};padding:11px 10px;overflow:hidden;white-space:nowrap;'
            f'font-family:{JAK};font-size:11px;font-weight:800;letter-spacing:3px;text-transform:uppercase;color:{color};">{texto}</td></tr>')


def email_luminus_enero():
    """LUMINUS continúa en enero, en estilo moderno."""
    url = LANDING + '?utm_source=email-luminus-enero'
    INK = '#2b2722'; SOFT = '#6f675e'; G = '#b8955a'; BEIGE = '#e9e2d6'
    circulos = ''.join(
        f'<td align="center" style="padding:0 7px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td width="88" height="88" align="center" valign="middle" style="width:88px;height:88px;border:1px solid {INK};border-radius:44px;'
        f'font-family:{JAK};font-size:11px;font-weight:800;letter-spacing:1px;text-transform:uppercase;color:{INK};">{t}</td></tr></table></td>'
        for t in ['Limpia', 'Ilumina', 'Nutre'])
    chips = ''.join(
        f'<span style="display:inline-block;margin:0 4px 8px;padding:8px 14px;border:1px solid #cfc6b8;border-radius:30px;'
        f'font-family:{JAK};font-size:12px;color:{INK};background:#ffffff;">{t}</span>'
        for t in ['Diagnóstico con escáner', 'Limpieza coreana', 'Lemon Gommage', 'Masaje lifting Kobido', 'Vitamina C liposomada',
                  'Oxígeno Repair', 'Ultrasonidos', 'Mascarilla despigmentante', 'Masaje de manos'])
    def nota(texto, alinear):
        borde = 'border-bottom' 
        return (f'<p style="margin:0 0 6px;font-family:{JAK};font-size:12px;line-height:1.4;color:{INK};text-align:{alinear};">{texto}</p>'
                f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="{borde}:1px solid {INK};font-size:0;line-height:0;">&nbsp;</td></tr></table>')
    cuerpo = f"""
        {_nav(BASE + '/facial-luminus/media/logo-chakra.png', 46, 52, 'Chakra Wellness Center', [('faciales', url), ('packs', WA_PACKS), ('reservar', url)])}
        <tr><td class="px" align="center" style="padding:30px 40px 34px;background:#f7f5f1;">
          <p class="h1" style="margin:0;font-family:{JAK};font-size:46px;font-weight:800;line-height:1.02;letter-spacing:-1.5px;color:{INK};">mismo glow,<br>año nuevo.</p>
          <p style="margin:16px auto 0;max-width:420px;font-family:{JAK};font-size:14px;line-height:1.65;color:{SOFT};">LUMINUS ha tenido tanto éxito que lo mantenemos en enero. Nuestro ritual facial de 75 minutos para devolverle a tu piel la luz después de las fiestas.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:22px auto 0;"><tr><td>{_btn_linea('Reservar mi Luminus', url)}</td></tr></table>
        </td></tr>
        <tr><td style="padding:0;background:#f7f5f1;"><a href="{url}"><img src="{BASE}/facial-luminus/media/mascarilla-gemas.jpg" width="600" alt="Facial LUMINUS" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a></td></tr>
        {_ticker('Continúa en enero &nbsp;✦&nbsp; Luminus &nbsp;✦&nbsp; Continúa en enero', INK, '#e9d8b4')}
        <tr><td class="px" style="padding:46px 40px 10px;background:{BEIGE};">
          <p class="h1" style="margin:0;font-family:{JAK};font-size:38px;font-weight:800;line-height:1.02;letter-spacing:-1px;color:{INK};">empieza tu<br>ritual luminus</p>
          <p style="margin:16px 0 0;font-family:{JAK};font-size:14px;line-height:1.6;color:{SOFT};">Un tratamiento completo en cabina que<br><strong style="color:{INK};">limpia, ilumina y nutre</strong> tu piel.</p>
        </td></tr>
        <tr><td class="px" style="padding:24px 40px 6px;background:{BEIGE};">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td class="col" width="30%" valign="middle" style="padding:0 6px 14px 0;">{nota('Piel apagada<br>después de las fiestas', 'left')}{'<br>'}{nota('Apto para todo<br>tipo de piel', 'left')}</td>
            <td class="col" width="40%" align="center" valign="middle" style="padding:0 0 14px;"><img src="{BASE}/campanas-octubre/media/luminus-circulo.jpg" width="200" height="200" alt="" style="display:block;border:0;width:200px;height:200px;border-radius:100px;margin:0 auto;"></td>
            <td class="col" width="30%" valign="middle" style="padding:0 0 14px 6px;">{nota('Luz y frescura<br>desde la 1.ª sesión', 'right')}{'<br>'}{nota('75 minutos<br>solo para ti', 'right')}</td>
          </tr></table>
        </td></tr>
        <tr><td align="center" style="padding:20px 30px 8px;background:{BEIGE};">
          <p style="margin:0 0 18px;font-family:{JAK};font-size:15px;font-weight:800;color:{INK};">Tus esenciales para una piel <span style="text-transform:uppercase;">luminosa</span>.</p>
          <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>{circulos}</tr></table>
        </td></tr>
        <tr><td class="px" align="center" style="padding:30px 34px 10px;background:{BEIGE};">
          <p style="margin:0 0 14px;font-family:{JAK};font-size:11px;font-weight:800;letter-spacing:3px;text-transform:uppercase;color:{SOFT};">Qué incluye</p>
          <div style="line-height:1;">{chips}</div>
        </td></tr>
        <tr><td align="center" style="padding:26px 30px 48px;background:{BEIGE};">{_btn_linea('Empezar mi ritual Luminus', url)}</td></tr>
        <tr><td class="px" align="center" bgcolor="{INK}" style="background:{INK};padding:40px 36px 42px;">
          <p style="margin:0;font-family:{SCRIPT};font-size:46px;line-height:1;color:#e9d8b4;">Ideal para regalar</p>
          <p style="margin:14px 0 22px;font-family:{JAK};font-size:14px;line-height:1.6;color:#d6cfc4;">¿Aún te falta un regalo de Reyes? Un LUMINUS siempre acierta.</p>
          {_btn_linea('Escríbenos por WhatsApp', WA_LUMINUS_ENERO, '#f7f5f1')}
        </td></tr>"""
    pie = ('<strong style="color:#2b2722;">Chakra Wellness Center by Espai Vital</strong><br>'
           'Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>'
           f'<a href="{WA_LUMINUS_ENERO}" style="color:#8b8379;">WhatsApp 633 38 81 52</a> · info@chakracenterbenissa.com<br>')
    return _moderno('LUMINUS continúa en enero · Chakra',
                    'Ha tenido tanto éxito que seguimos: el facial LUMINUS continúa en enero en Chakra.', cuerpo, pie)


def email_pilates_enero_gratis():
    """Enero: primera clase gratis en Espai Pilates, en estilo moderno."""
    url = BASE + '/pilates-clase-gratis/?utm_source=email-ofertas-enero'
    INK = '#2b2722'; SOFT = '#6f675e'; TAUPE = '#8a7b6e'; V = '#7db7a3'
    def resena(texto, autor):
        return (f'<td class="col" width="50%" valign="top" style="padding:0 6px 12px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td style="background:#ffffff;border:1px solid #e2ddd4;border-radius:14px;padding:20px 18px;">'
                f'<p style="margin:0;font-size:12px;letter-spacing:2px;color:#d9a43a;">★★★★★</p>'
                f'<p style="margin:8px 0 10px;font-family:{JAK};font-size:13px;line-height:1.55;color:{INK};">“{texto}”</p>'
                f'<p style="margin:0;font-family:{JAK};font-size:11px;font-weight:800;color:{TAUPE};">{autor} · Google</p></td></tr></table></td>')
    cuerpo = f"""
        {_nav(BASE + '/campanas-octubre/media/logo-espai-pilates.png', 120, 51, 'Espai Pilates Reformer', [('clases', url), ('reservar', url)])}
        <tr><td style="padding:0;background:#f7f5f1;"><a href="{url}"><img src="{BASE}/campanas-octubre/media/pilates-enero-hero.jpg" width="600" alt="Enero: tu primera clase de Pilates Reformer" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></a></td></tr>
        <tr><td class="px" align="center" style="padding:0 46px;background:#f7f5f1;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" bgcolor="{TAUPE}" style="background:{TAUPE};padding:30px 24px 30px;">
              <p style="margin:0;font-family:{JAK};font-size:64px;font-weight:800;line-height:1;letter-spacing:-2px;color:#ffffff;">GRATIS</p>
              <p style="margin:10px 0 0;font-family:{JAK};font-size:14px;color:#f1ebe4;">Tu primera clase de Pilates Reformer<br>durante todo enero</p>
              <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:20px auto 0;"><tr><td>{_btn_linea('Quiero mi clase gratis', url, '#ffffff')}</td></tr></table>
            </td>
          </tr></table>
        </td></tr>
        <tr><td class="px" align="center" style="padding:36px 50px 10px;background:#f7f5f1;">
          <p style="margin:0;font-family:{JAK};font-size:15px;line-height:1.7;color:{SOFT};">Año nuevo, propósito nuevo. Si este año quieres <strong style="color:{INK};">moverte más y sentirte mejor</strong>, empieza probando el Reformer sin pagar nada.</p>
        </td></tr>
        {_ticker('Más fuerza &nbsp;✦&nbsp; Mejor postura &nbsp;✦&nbsp; Sin impacto', '#f7f5f1', V)}
        <tr><td class="px" style="padding:14px 34px 10px;background:#f7f5f1;">
          <p style="margin:0 0 16px;text-align:center;font-family:{SCRIPT};font-size:40px;line-height:1;color:{INK};">Lo que dicen nuestras alumnas</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            {resena('Reformer Pilates es una experiencia que engancha desde la primera clase.', 'Sofi')}
            {resena('En mi caso tengo una hernia discal y están todo el tiempo pendientes de modificar los ejercicios para no lesionarme.', 'Sandra Milena H.')}
          </tr></table>
        </td></tr>
        <tr><td align="center" style="padding:22px 30px 50px;background:#f7f5f1;">
          <p style="margin:0 0 18px;font-family:{JAK};font-size:22px;font-weight:800;letter-spacing:-0.5px;color:{INK};">¿empezamos?</p>
          {_btn_linea('Reservar mi clase gratis', url, '#ffffff', INK)}
          <p style="margin:14px 0 0;font-family:{JAK};font-size:12px;color:{SOFT};">o escríbenos por <a href="{WA_PILATES}" style="color:{INK};font-weight:600;">WhatsApp 623 70 12 70</a> · C/ Calpe 5, Benissa</p>
        </td></tr>"""
    pie = ('<strong style="color:#2b2722;">Espai Pilates Reformer · by Espai Vital</strong><br>'
           'Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>'
           f'<a href="{WA_PILATES}" style="color:#8b8379;">WhatsApp 623 70 12 70</a> · info@espaivitalbenissa.com<br>')
    return _moderno('Enero: tu primera clase de Pilates Reformer, gratis',
                    'Todo enero, tu primera clase de Pilates Reformer es gratis.', cuerpo, pie)


def email_feliz_2027():
    """Feliz año nuevo, mail conjunto de las tres marcas en estilo moderno."""
    INK = '#2b2722'; SOFT = '#6f675e'; BEIGE = '#e9e2d6'
    lum = LANDING + '?utm_source=email-feliz-2027'
    pil = BASE + '/pilates-clase-gratis/?utm_source=email-feliz-2027'
    def tarjeta(img, alt, etiqueta, titulo, texto, cta, url, color):
        return (f'<td class="col" width="50%" valign="top" style="padding:0 7px 14px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
                f'<td style="background:#ffffff;border-radius:16px;overflow:hidden;">'
                f'<a href="{url}"><img src="{img}" width="266" alt="{alt}" style="display:block;border:0;width:100%;height:auto;border-radius:16px 16px 0 0;"></a>'
                f'<div style="padding:18px 18px 22px;">'
                f'<p style="margin:0;font-family:{JAK};font-size:10px;font-weight:800;letter-spacing:2px;text-transform:uppercase;color:{color};">{etiqueta}</p>'
                f'<p style="margin:8px 0 6px;font-family:{JAK};font-size:20px;font-weight:800;line-height:1.1;letter-spacing:-0.5px;color:{INK};">{titulo}</p>'
                f'<p style="margin:0 0 16px;font-family:{JAK};font-size:13px;line-height:1.55;color:{SOFT};">{texto}</p>'
                f'{_btn_linea(cta, url)}</div></td></tr></table></td>')
    cuerpo = f"""
        <tr><td style="padding:0;background:{INK};"><img src="{BASE}/campanas-octubre/media/feliz-2027-hero.jpg" width="600" alt="Feliz 2027 · Chakra, Espai Pilates y Espai Vital" style="display:block;border:0;width:100%;max-width:600px;height:auto;"></td></tr>
        <tr><td class="px" align="center" style="padding:44px 50px 38px;background:#f7f5f1;">
          <p class="h1" style="margin:0;font-family:{JAK};font-size:40px;font-weight:800;line-height:1.04;letter-spacing:-1.2px;color:{INK};">gracias por<br>este año juntos.</p>
          <p style="margin:18px 0 0;font-family:{JAK};font-size:15px;line-height:1.7;color:{SOFT};">2026 ha sido el año en que abrimos <strong style="color:{INK};">Chakra</strong> y renovamos <strong style="color:{INK};">Espai Pilates</strong>, y lo hemos vivido con vosotros. Os deseamos un 2027 lleno de salud, calma y momentos para cuidaros.</p>
        </td></tr>
        {_ticker('Feliz 2027 &nbsp;✦&nbsp; Salud &nbsp;✦&nbsp; Calma &nbsp;✦&nbsp; Bienestar', INK, '#e9d8b4')}
        <tr><td class="px" style="padding:44px 33px 10px;background:{BEIGE};">
          <p style="margin:0 0 6px;text-align:center;font-family:{SCRIPT};font-size:42px;line-height:1;color:{INK};">Empieza el año cuidándote</p>
          <p style="margin:0 0 24px;text-align:center;font-family:{JAK};font-size:13px;color:{SOFT};">Lo que te espera en enero</p>
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            {tarjeta(BASE + '/campanas-octubre/media/luminus-circulo.jpg', 'Facial LUMINUS', 'Chakra', 'LUMINUS continúa', 'Nuestro ritual facial de 75 minutos se queda en enero.', 'Reservar', lum, '#b8955a')}
            {tarjeta(BASE + '/campanas-octubre/media/pilates-enero-cuadrado.jpg', 'Pilates Reformer', 'Espai Pilates', 'Primera clase gratis', 'Prueba el Reformer sin pagar nada durante todo enero.', 'Quiero mi clase', pil, '#4f8a76')}
          </tr></table>
        </td></tr>
        <tr><td class="px" align="center" style="padding:10px 40px 46px;background:{BEIGE};">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" style="background:#ffffff;border-radius:16px;padding:24px 22px;">
              <p style="margin:0;font-family:{JAK};font-size:10px;font-weight:800;letter-spacing:2px;text-transform:uppercase;color:#2f6f99;">Espai Vital</p>
              <p style="margin:8px 0 14px;font-family:{JAK};font-size:15px;line-height:1.55;color:{INK};">Fisioterapia y estética para empezar el año sin tensiones.</p>
              {_btn_linea('Pedir cita', WA_ESPAI_NAV)}
            </td>
          </tr></table>
        </td></tr>
        <tr><td class="px" align="center" bgcolor="{INK}" style="background:{INK};padding:42px 36px 44px;">
          <p style="margin:0;font-family:{SCRIPT};font-size:48px;line-height:1;color:#e9d8b4;">Feliz año nuevo</p>
          <p style="margin:14px 0 0;font-family:{JAK};font-size:13px;letter-spacing:1px;color:#d6cfc4;">El equipo de Chakra, Espai Pilates y Espai Vital ♡</p>
        </td></tr>"""
    pie = ('<strong style="color:#2b2722;">Chakra Wellness Center · Espai Pilates Reformer · Espai Vital</strong><br>'
           'Clínica Espai Vital SLP · C/ Benidoleig 31, bajo · 03720 Benissa (Alicante)<br>'
           f'Chakra <a href="{WA_LUMINUS_ENERO}" style="color:#8b8379;">633 38 81 52</a> · Espai Vital <a href="{WA_ESPAI_NAV}" style="color:#8b8379;">648 79 59 83</a> · Pilates <a href="{WA_PILATES}" style="color:#8b8379;">623 70 12 70</a><br>')
    return _moderno('Feliz 2027 · Chakra, Espai Pilates y Espai Vital',
                    'Gracias por este año juntos. Os deseamos un 2027 lleno de salud y calma.', cuerpo, pie)


EMAILS = {
    'email-feliz-2027': email_feliz_2027(),
    'email-luminus-enero': email_luminus_enero(),
    'email-pilates-ofertas-enero': email_pilates_enero_gratis(),
    'email-navidad-horario': email_navidad_horario(),
    'email-packs-cremas-en': email_packs_cremas_en(),
    'email-pilates-enero-en': email_pilates_enero_en(),
    'email-pilates-enero': email_pilates_enero(),
    'email-packs-cremas': email_packs_cremas(),
    'email-navidad': email_navidad(),
    'email-clase-essential': email_clase_essential('es'),
    'email-clase-essential-en': email_clase_essential('en'),
    'email-bons-recordatorio': email_bons_recordatorio(),
    'email-bons-consum': email_bons_consum(),
    'email-bienvenida-adri': email_bienvenida_adri(),
    'email-gracias': email_gracias(),
    'email-recordatorio': email_recordatorio(),
    'email-nueva-fecha': email_nueva_fecha(),
    'email-inauguracion': email_invitacion(),
    'email-pilates-precios': email_precios(
        'pilates', 'tu plan de Pilates', 'Hola, vengo del email y quiero mantener mi tarifa actual de Pilates 😊',
        'Tu precio actual, solo hasta el domingo · Espai Pilates Reformer',
        'Hasta el domingo 25 de octubre mantienes tu precio de siempre.',
        'Espai Pilates Reformer · by Espai Vital'),
    'email-estetica-precios': email_precios(
        'espai', 'tu tratamiento o bono de estética', 'Hola, vengo del email y quiero mantener mi tarifa actual de estética 😊',
        'Tu precio actual, solo hasta el domingo · Estética Espai Vital',
        'Hasta el domingo 25 de octubre mantienes tu precio de siempre en estética.',
        'Espai Vital · Fisioteràpia i Estètica'),
}

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    os.makedirs(os.path.join(here, 'vista-previa'), exist_ok=True)
    local = {
        BASE + '/facial-luminus/media/logo-chakra.png': ('facial-luminus/media/logo-chakra.png', 'image/png'),
        BASE + '/facial-luminus/media/email-mascarilla.jpg': ('facial-luminus/media/email-mascarilla.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/logo-espai-vital.png': ('campanas-octubre/media/logo-espai-vital.png', 'image/png'),
        BASE + '/campanas-octubre/media/logo-espai-pilates.png': ('campanas-octubre/media/logo-espai-pilates.png', 'image/png'),
        BASE + '/campanas-octubre/media/cartel-inauguracion.jpg': ('campanas-octubre/media/cartel-inauguracion.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/inauguracion-foto.jpg': ('campanas-octubre/media/inauguracion-foto.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/video-inauguracion.jpg': ('campanas-octubre/media/video-inauguracion.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/video-adri-2.jpg': ('campanas-octubre/media/video-adri-2.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/adri-avatar-2.jpg': ('campanas-octubre/media/adri-avatar-2.jpg', 'image/jpeg'),
        BASE + '/facial-luminus/media/mascarilla-gemas.jpg': ('facial-luminus/media/mascarilla-gemas.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/luminus-circulo.jpg': ('campanas-octubre/media/luminus-circulo.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/pilates-enero-hero.jpg': ('campanas-octubre/media/pilates-enero-hero.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/feliz-2027-hero.jpg': ('campanas-octubre/media/feliz-2027-hero.jpg', 'image/jpeg'),
        BASE + '/campanas-octubre/media/pilates-enero-cuadrado.jpg': ('campanas-octubre/media/pilates-enero-cuadrado.jpg', 'image/jpeg'),
    }
    for nombre, html in EMAILS.items():
        open(os.path.join(here, nombre + '.html'), 'w').write(html)
        prev = html
        for url, (ruta, mime) in local.items():
            prev = prev.replace(url, f'data:{mime};base64,' + base64.b64encode(open(os.path.join(root, ruta), 'rb').read()).decode())
        open(os.path.join(here, 'vista-previa', nombre + '.html'), 'w').write(prev)
        print('ok', nombre)
