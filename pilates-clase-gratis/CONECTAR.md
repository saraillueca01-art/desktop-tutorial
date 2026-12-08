# Conectar la landing de la clase gratis con una hoja de Google

1. En Google Drive, crea una hoja de cálculo nueva, por ejemplo "Leads Clase Gratis Pilates".
2. En la hoja, abre **Extensiones > Apps Script**.
3. Borra lo que haya y pega el contenido de `google-apps-script/PilatesClaseGratis.gs`. Guarda.
4. Pulsa **Implementar > Nueva implementación**. En el engranaje elige **Aplicación web**.
   - Ejecutar como: **Yo**
   - Quién tiene acceso: **Cualquier usuario**
5. Pulsa **Implementar**, acepta los permisos y copia la **URL de la aplicación web** (termina en `/exec`).
6. Pon esa URL en `index.html`, en `data-endpoint=""` del formulario.

Mientras `data-endpoint` esté vacío, el formulario abre WhatsApp con los datos en vez de guardarlos en la hoja.
