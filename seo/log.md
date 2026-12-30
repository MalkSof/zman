# Weekly SEO log

What the Monday task did, newest first. It reads this before starting, so
it does not repeat itself, and can see later what worked.

## 2026-12-30 (pedido por el dueño)

**Cambio:** botón «Ver demo» en la primera pantalla de la portada. Abre el panel con datos inventados, sin crear una cuenta (`https://app.tuhoravale.com/demo`, fuera de los buscadores). Sin cambios de SEO.

## 2026-12-29, cuarto cambio (pedido por el dueño)

**Cambio:** la página de privacidad cuenta qué se guarda al facturar en ARCA. Sin cambios de SEO.

## 2026-12-29, tercer cambio (pedido por el dueño)

**Cambio:** las facturas de ARCA ya no figuran como «Muy pronto», y se suma la página `factura-arca-desde-tus-horas`. Dice que hay cupo limitado para conectar CUIT: no quitar esa frase sin que lo pida el dueño.

## 2026-12-29, segundo cambio (pedido por el dueño)

**Cambio:** portada nueva, con pantallas de la app, y cuatro páginas por función: `registro-de-horas-automatico`, `rentabilidad-por-cliente`, `metas-con-semaforo` y `conectar-claude-con-tus-horas`. Están en `scripts/features.py`. No se midieron posiciones.

**Próximo lunes:** enlazar esas páginas desde las notas donde ayuden, y no escribir notas para las mismas búsquedas.

## 2026-12-29 (fuera de la corrida semanal, pedido por el dueño)

**Cambio:** la portada enlaza a crear la cuenta y a entrar desde la primera pantalla, y la calculadora invita a descargar la app o a probar el panel. Antes, el único enlace de la portada a crear la cuenta estaba en los planes. No se hicieron búsquedas.

**Próximo lunes:** siguen los pendientes de la entrada de abajo.

## 2026-12-28

**Búsquedas** (buscador del agente, con resultados de EE. UU.; no es Google Argentina, así que no es una medición de posición). tuhoravale.com no apareció en ninguna.

- `Tu Hora Vale app`: nada con ese nombre; salen apps de horarios de App Store y Google Play. Parece que el sitio todavía no está indexado ahí.
- `app para registrar horas por cliente freelancer`: Harvest, ClickUp, Flowlu y tiendas de apps, varios en portugués.
- `cuánto cobrar la hora como freelancer`: Clockify, Payoneer, Harvest, freelancermap, IEBS, Crehana.
- `time tracker automático sin cronómetro Windows`: Timing, Clockify, Harvest, Jibble, Memtime.
- `planilla de horas por cliente`: Everhour, Clockify, Harvest, ClickUp.

**Cambio:** `planilla-de-horas-por-cliente-excel`. Título y descripción más directos; límites del archivo (600 filas de horas, 21 clientes); ejemplo del resumen con las filas que trae; cómo sumar horas; qué mandarle al cliente, con enlace a la nota del informe. Corregido: el archivo trae cuatro hojas, no tres. Los datos salen del .xlsx del repositorio, comprobado con LibreOffice. No se agregaron datos externos: no se pudieron abrir `support.microsoft.com` ni `clockify.me` (red de la sesión).

**Próximo lunes:**
- Comprobar en Google Search Console si el sitio está indexado y con qué búsquedas aparece; si no está, enviar el sitemap (es una tarea de una persona).
- Permitir en la red de la tarea los sitios que haga falta leer (support.microsoft.com, clockify.me, arca.gob.ar).
- Revisar `control-de-horas-por-cliente` para la búsqueda de app para registrar horas por cliente.
