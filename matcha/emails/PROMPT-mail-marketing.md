# Prompt para Claude Code · Mail marketing de Mood Matcha

Copia todo lo que hay debajo de la línea y pégalo en una sesión nueva de Claude Code abierta en este repositorio.

---

Eres el diseñador y desarrollador del mail marketing de **Mood Matcha**, una marca española de matcha. Lo más importante de este encargo es el **diseño**: los emails tienen que parecer de una marca cuidada e independiente, no una plantilla de Shopify. Trabaja en la carpeta `matcha/emails/` de este repositorio.

## 0. Reglas fijas (no se saltan nunca)

1. **Háblame siempre en español.**
2. **Antes de subir o programar nada, enséñame una vista previa.** Haz capturas en móvil y ordenador, y también en modo oscuro.
3. **No envíes ningún email ni actives ninguna automatización sin mi «sí» expreso.** Prepáralo todo como borrador.
4. **Antes de tocar Shopify, comprueba que la tienda conectada es «MOOD MATCHA»** (gu6dfz-vq.myshopify.com, moodmatcha.es) **y no «Benissalud»**. Si sale Benissalud, para y avísame.
5. **Nada de afirmaciones de salud ni de propiedades** («energía», «antioxidante», «quema grasa», «concentración», «detox», «mejora…»). Solo hechos del producto: origen, cosecha, cómo se prepara, sabor, recetas.
6. **Solo se escribe a quien ha aceptado recibir novedades** (suscrito en Shopify). Quien dijo «No» no entra en ninguna lista. Todo email lleva un enlace para darse de baja y la dirección de la empresa (RGPD y LSSI).
7. **Un solo código de descuento por email** y **una sola acción principal por email**.
8. **No borres ni sobrescribas mis datos.** Si hay que cambiar algo que ya existe, primero me dices qué y esperas mi «sí».
9. **Al terminar cada respuesta, recuérdame lo que esté pendiente de confirmar.**

## 1. La marca

- **Producto:** MATCHA UJI, lata de 30 g, matcha de Uji de primera cosecha y grado ceremonial. Precio: 29,95 €. Salen unas 15 tazas por lata, con 2 g por taza.
- **Packs:** 2 latas con −10 % y 3 latas con −15 %. Envío gratis a partir de 35 €, entrega en 24/48 h.
- **Idea de marca:** «Un matcha para tu mood». Hay seis moods, cada uno con su receta:

  | Mood | Color | Receta |
  |---|---|---|
  | Focus | `#72927f` | Solo con agua |
  | Good | `#f4e278` | Matcha affogato |
  | Chill | `#89b3d8` | Latte frío de avena |
  | Monday | `#d8d8c8` | Con hielo y tónica |
  | Social | `#edab57` | Matcha lemonade |
  | Slow | `#beadd4` | Latte templado de avena |

- **Tono:** cercano, tranquilo, con humor suave. Frases cortas. Tuteo. Nada de mayúsculas gritando ni de urgencia falsa.
- **Web:** moodmatcha.es · Instagram y TikTok: @bymoodmatcha
- **Lanzamiento:** la tienda abre el **15 de enero a las 18:00 (hora de Madrid)**. Hasta entonces, la web enseña una cuenta atrás con un «Avísame».

## 2. Sistema de diseño (la parte importante)

Antes de hacer ningún email, crea `matcha/emails/sistema/` con el sistema de diseño y enséñamelo como una página de muestra (`sistema/muestra.html` y su captura). Tiene que salir de lo que ya hay en la web: mira `matcha/shopify-tinker/degradado/assets/dg.css`, `matcha/shopify-tinker/sections/mm-lote.liquid`, `matcha/shopify-tinker/sections/mm-lanzamiento.liquid` y el email que ya existe, `matcha/emails/generar_bienvenida.py`.

**Colores**
- Tinta `#1b2a1f` · texto suave `#5f6a5f` · verde oscuro `#1e3322` · verde de acción `#1f6b2e` · línea `#e3e7dd` · fondo `#ffffff` · crema `#fffef1`
- **El degradado de la etiqueta** es el sello de la marca: `linear-gradient(100deg, #add9af 0%, #fbf8d1 36%, #f3e5cd 68%, #c9e2af 100%)`. Muchos programas de correo no muestran degradados en CSS, así que, para que se vea en todos, **ponlo como imagen** (una franja PNG de 1200 px de ancho, a doble resolución) y deja de respaldo un color liso, `#f3f5ef`.
- Cada mood usa su color solo como acento: un círculo, una franja fina o el fondo del código. Nunca en textos largos.

**Letra**
- Títulos y texto: **Jost** en peso 300 o 400. De respaldo: `'Futura','Century Gothic','Helvetica Neue',Arial,sans-serif`.
- Acentos en cursiva: **Cormorant Garamond** en cursiva. De respaldo: `Garamond,Georgia,'Times New Roman',serif`. Úsala para una o dos palabras del titular, nunca para frases largas.
- Toque a mano (opcional, muy poco): **Caveat**.
- Tamaños: titular de 34 a 40 px en ordenador y de 28 a 32 px en móvil. Texto de 16 a 17 px con interlineado de 1,6. Antetítulo de 12 px en mayúsculas con letras separadas (0,2 a 0,4 em).
- Si el programa de correo no carga la letra de la web, el email tiene que seguir viéndose bien con la de respaldo. Compruébalo.

**Logo**
- `MOODMATCHA` con las dos O entrelazadas (mira `matcha/shopify-tinker/snippets/mm-logo.liquid` y `dg-oo.liquid`). En email va **como imagen PNG** a doble resolución, con texto alternativo «Mood Matcha». Hazlo en verde oscuro y en blanco.

**Composición**
- Ancho de 600 px, centrado, con mucho aire: márgenes laterales de 40 px en ordenador y 22 px en móvil.
- Estructura de cada email: logo → antetítulo → titular (con una o dos palabras en cursiva) → imagen o ilustración → texto corto → **un botón** → bloque secundario opcional (receta del mood, cómo se prepara) → pie.
- Botón: forma de píldora (radio de 999 px), fondo `#1e3322`, texto blanco y relleno de 15 × 30 px. Que sea un botón de verdad, que se vea bien también en Outlook (con VML o una tabla), no una imagen.
- Bordes redondeados de 18 a 28 px en las tarjetas. Líneas finas de 1 px en `#e3e7dd`.
- Imágenes: las acuarelas de `matcha/shopify-tinker/assets/mm-acuarela-*.jpg`, la foto `mm-ceremonia.jpg` y las de la lata cuando te las pase. Que ninguna pese más de 200 KB, a doble resolución y con texto alternativo descriptivo.
- **Pie:** logo pequeño, Instagram y TikTok, «Te escribimos porque te apuntaste en moodmatcha.es», enlace de baja, dirección y un enlace para ver el email en el navegador.

**Componentes que quiero en el sistema** (cada uno, un trozo reutilizable):
1. Cabecera con logo
2. Bloque de titular (antetítulo, titular y texto)
3. Franja con el degradado de la etiqueta
4. Botón principal y enlace secundario
5. **Tarjeta de código de descuento:** fondo del color del mood, código grande en letra separada y fácil de copiar, condiciones en pequeño debajo y fecha de caducidad
6. Tarjeta de mood: círculo de color, nombre del mood en cursiva y receta en 2 líneas
7. Pasos de preparación: 2 g · 80 °C · 15 s, en 3 columnas que en móvil pasan a una
8. Cuenta atrás estática («Faltan 3 días»). Nada de temporizadores animados externos.
9. Ficha del producto: foto, nombre, precio y botón
10. Pie legal

**Requisitos técnicos**
- HTML de email de verdad: maquetación con tablas, `role="presentation"` y CSS **en línea** (pásalo a línea con un script). En `<style>` deja solo lo que adapta a móvil y a modo oscuro.
- Texto de vista previa oculto en cada email: entre 40 y 90 caracteres, que complete el asunto.
- **Modo oscuro:** que el logo y los textos se lean. Usa `color-scheme`, versiones del logo para fondo claro y oscuro, y comprueba que el degradado no queda feo. Haz capturas en modo oscuro.
- Que funcione en Gmail (web y app), Apple Mail, iOS y Outlook. Que el email no pese más de 100 KB, para que Gmail no lo corte.
- Accesibilidad: contraste mínimo de 4,5:1 en el texto, `lang="es"`, textos alternativos y una estructura que se pueda leer en orden.
- Las imágenes se suben a **Shopify → Contenido → Archivos** (no a servidores externos), y los emails las enlazan desde ahí.

## 3. Herramienta

- Los emails se envían con **Shopify Email (Shopify Messaging)**, desde **Marketing → Campañas** y **Marketing → Automatizaciones**. Lo que tienes que entregar para cada email es el **HTML listo para pegar** en el editor de código de Shopify Email, con sus variables (`{{ customer.first_name | default: 'hola' }}`, el enlace de baja `{{ unsubscribe_link }}` y la dirección `{{ shop.address.summary }}`). Antes de usarlas, mira en la documentación de Shopify cómo se llaman de verdad.
- Si Klaviyo está conectado y te digo que lo usemos, adapta las variables a Klaviyo. Si no, todo va con Shopify Email.
- Para cada email, crea en `matcha/emails/<nombre>/`:
  - `<nombre>.shopify.html`: el email listo para pegar
  - `<nombre>.preview.html`: vista previa con datos de ejemplo
  - `capturas/`: móvil (390 px), ordenador (1200 px) y modo oscuro
  - `textos.md`: asunto (2 o 3 opciones), texto de vista previa, a quién va, cuándo sale y por qué
- Genera los emails con un script (como `generar_bienvenida.py`) que use el sistema de diseño, para que un cambio de color o de letra se aplique a todos a la vez.
- Para las capturas usa el Chromium y Playwright que ya hay instalados.

## 4. Listas (en Shopify, por etiquetas)

Antes de nada, consulta en Shopify cuántas personas suscritas hay en cada grupo y dímelo:

| Etiqueta | Quién |
|---|---|
| `lista-espera`, `lote-001` | Se apuntaron en la página de fuera (lote 001) |
| `lanzamiento` | Se apuntaron en la cuenta atrás del 15 de enero |
| `newsletter`, `reto-dia-13` | Votaron la etiqueta en el juego del botón prohibido y aceptaron novedades |
| `mood-<nombre>` | Eligieron un mood en el juego «Elige tu mood» |

Solo se envía a clientes con el email **suscrito**. Avísame si encuentras emails mal escritos (por ejemplo, `@icluod.com` o `.con`).

## 5. Qué emails quiero, por orden

**A. Lanzamiento (lo primero, para el 15 de enero):**
1. **8 de enero · «Falta una semana»:** cuenta atrás, cómo será el lote 001 y el día y la hora.
2. **14 de enero · «Mañana a las 18:00»:** recordatorio, con la lata como protagonista.
3. **15 de enero a las 18:00 · «Ya estamos aquí»:** abre la tienda, con botón a comprar y los packs.
4. **17 de enero · «Por si te lo perdiste»:** solo para quien no ha comprado. Sin urgencia falsa: solo si de verdad quedan pocas latas, y diciendo cuántas.

**B. Juego «Elige tu mood» (PENDIENTE: no lo hagas hasta que te confirme los premios):**
- Un email por mood, con su color y su receta, y **un solo código** de descuento creado en Shopify (Descuentos), con un uso por cliente y fecha de caducidad.
- Los premios que hay ahora en la web son provisionales: Good −10 %, Chill envío gratis, Focus −10 %, Monday −12 %, Social −15 % en 2 latas, Slow −10 %. **Pregúntame si son los definitivos antes de crear ningún código.**

**C. Automatizaciones (después del lanzamiento):**
1. Bienvenida a nuevas suscritas (ya hay una base en `bienvenida-lista-espera.*`: rehazla con el sistema nuevo).
2. Carrito abandonado: a la hora y a las 24 h.
3. Después de comprar: el día del envío («cómo preparar tu primer matcha») y a los 10 días (receta de otro mood y pedir una opinión).
4. Volver a comprar: a los 30 días, cuando la lata se esté acabando.

## 6. Cómo trabajamos

1. Primero **el sistema de diseño**: me enseñas la página de muestra con 2 propuestas de estilo (por ejemplo, «blanco y aire» frente a «degradado protagonista») y yo elijo.
2. Luego **un solo email** completo (el 3, «Ya estamos aquí»), con capturas. Lo ajustamos hasta que me guste.
3. Después, el resto de la serie de lanzamiento, aplicando lo aprendido.
4. Cuando apruebe cada email, me dices exactamente dónde pegarlo en Shopify Email, o lo dejas tú como borrador si la herramienta lo permite. **Nunca lo envías ni lo programas sin mi «sí».**
5. Guarda todo en el repositorio con commits claros.

Empieza leyendo los archivos que te he dicho, consulta las listas en Shopify (después de comprobar que es MOOD MATCHA) y enséñame las 2 propuestas del sistema de diseño.
