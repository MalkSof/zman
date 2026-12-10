"""The pages of tuhoravale.com that are neither the landing nor the blog:
how to install, privacy, terms, the page for an address that does not exist,
and llms.txt. Used by build_site.py.

Each page is (path, title, description, body). What the privacy page says
about the app and the service is what their code does: change both together.
"""
from html import escape
from urllib.parse import quote

CONTACT = "https://malkadigital.com/#contacto"


def month(date):
    names = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    return "%d de %s de %s" % (int(date[8:10]), names[int(date[5:7]) - 1], date[:4])


def article(title, updated, body):
    return ('    <article class="post">\n      <a class="post-back" href="../">← Inicio</a>\n      <h1>%s</h1>\n'
            '      <p class="post-meta">Actualizado el <time datetime="%s">%s</time></p>\n%s\n    </article>') % (title, updated, month(updated), body)


def send_links(site):
    """Links that let a phone send the install page to its owner's computer."""
    text = "Tu Hora Vale, para instalar en la compu: %sdescargar/" % site
    return ("mailto:?subject=%s&body=%s" % (quote("Instalar Tu Hora Vale"), quote(text)), "https://wa.me/?text=%s" % quote(text))


def download(site, repo, installer, version, command, cloud, trial_days, updated):
    mail, whatsapp = send_links(site)
    body = """      <p>Tu Hora Vale es gratis y open source. Funciona en Windows 10 y 11, no pide cuenta y guarda todo en tu computadora. Hay dos formas de instalarla: con un comando, que es la más directa, o bajando el instalador.</p>

      <h2>Con un comando</h2>
      <ol>
        <li><b>Abrí PowerShell.</b> Tocá el menú Inicio, escribí <b>PowerShell</b> y tocá Enter. Se abre una ventana azul o negra donde se escribe.</li>
        <li><b>Copiá este comando, pegalo en esa ventana y tocá Enter.</b>
          <div class="command"><code id="install-command">%(command)s</code><button type="button" data-copy="install-command">Copiar</button></div></li>
        <li><b>Listo.</b> En unos segundos la app queda instalada y se abre sola.</li>
      </ol>
      <p class="post-note">Qué hace el comando: baja el instalador de la versión %(version)s desde GitHub, comprueba que sea el archivo publicado y lo ejecuta. No pide permisos de administrador y podés <a href="../install.ps1">leerlo antes de usarlo</a>. El mismo comando sirve para actualizar la app cuando salga una versión nueva.</p>
      <p class="post-note">Por qué así no aparece el cartel azul: Windows lo muestra con los instaladores sin firma digital que se bajan desde un navegador. El instalador es el mismo en los dos casos; lo que cambia es cómo llega a tu computadora.</p>

      <h2>Bajando el instalador</h2>
      <p><a class="btn ghost" href="%(installer)s">Descargar el instalador para Windows</a></p>
      <p class="post-note">Versión %(version)s · unos 4 MB · licencia MIT</p>
      <ol>
        <li><b>Abrí el instalador que bajaste.</b> Windows muestra un cartel azul que dice «Windows protegió su PC».</li>
        <li><b>Tocá «Más información» y después «Ejecutar de todas formas».</b> El cartel aparece porque el instalador todavía no tiene firma digital, no porque haya detectado algo. El código es abierto y lo podés revisar en <a href="%(repo)s">GitHub</a>.</li>
        <li><b>Seguí los pasos del instalador</b> y abrí la app al terminar.</li>
      </ol>

      <h2>Después de instalarla</h2>
      <ol>
        <li><b>Buscala al lado del reloj.</b> La app queda en la bandeja del sistema y empieza a registrar sola.</li>
        <li><b>Activá «Iniciar con el sistema»</b> en la app, para que arranque cuando prendés la computadora y no se pierda ningún día.</li>
        <li><b>Cargá tu primer cliente</b> con una palabra del título de la ventana, su sitio o una app. Desde ahí las horas se asignan solas.</li>
      </ol>

      <h2>¿Estás en el celular?</h2>
      <p>La app se instala en una computadora con Windows. Mandate el link y lo instalás cuando estés en la compu:</p>
      <p><a class="btn ghost" href="%(mail)s">Mandármelo por mail</a> <a class="btn ghost" href="%(whatsapp)s">Mandármelo por WhatsApp</a></p>
      <p>Mientras tanto podés <a href="../demo/">tocar la demo</a> o <a href="%(cloud)s/signup">crear tu cuenta del panel web</a>, que tiene %(trial_days)d días de prueba sin tarjeta.</p>

      <h2>Otros archivos</h2>
      <p>En la <a href="%(repo)s/releases/latest">página de la versión</a> están también la extensión de navegador, que sirve para bloquear sitios que distraen, y <code>zman.exe</code>, la herramienta de terminal.</p>

      <h2>Lo que hay que saber</h2>
      <ul>
        <li>Windows 10 u 11 de 64 bits. macOS y Linux todavía no están soportados.</li>
        <li>No registra teclas ni capturas de pantalla. Qué guarda y dónde está explicado en <a href="../privacidad/">privacidad</a>.</li>
        <li>Si tenías instalada la versión anterior, que se llamaba ZMAN_OLD, el instalador la reemplaza y conserva tus datos.</li>
      </ul>
      <script src="../copy.js" defer></script>""" % dict(installer=installer, version=version, command=escape(command), repo=repo, mail=mail, whatsapp=whatsapp,
                                                        cloud=cloud, trial_days=trial_days)
    return ("descargar/", "Descargar Tu Hora Vale para Windows, gratis",
            "Instalá Tu Hora Vale en Windows 10 y 11 con un comando o con el instalador: los pasos de cada forma y cómo dejarla andando en un minuto.",
            article("Descargar Tu Hora Vale para Windows", updated, body))


def privacy(repo, cloud, updated):
    body = """      <p>Tu Hora Vale es un producto de MalkaDigital. Esta página cuenta qué datos registra la app, cuáles salen de tu computadora y cuáles guardamos nosotros. El código es abierto, así que todo lo que dice acá se puede verificar en <a href="%(repo)s">GitHub</a>.</p>

      <h2>La app, sin cuenta</h2>
      <p>La app registra cuatro cosas: el nombre de la aplicación en uso, el título de la ventana, la dirección del sitio abierto en el navegador y por cuánto tiempo.</p>
      <ul>
        <li>No registra teclas, capturas de pantalla ni el contenido de las páginas.</li>
        <li>Saltea las ventanas privadas del navegador.</li>
        <li>Podés excluir cualquier app, título de ventana o sitio: lo excluido nunca se escribe en disco.</li>
        <li>Todo se guarda en un archivo en tu computadora. Sin cuenta, nada sale de ahí y nosotros no recibimos nada.</li>
      </ul>

      <h2>Si la conectás con un asistente de IA</h2>
      <p>Cuando conectás Claude o ChatGPT, el asistente recibe totales: tiempo por categoría, por app, por sitio y por cliente. No recibe títulos de ventana ni nada de lo que escribiste. Lo que el asistente hace con esos totales depende de la empresa que lo ofrece y de su propia política.</p>

      <h2>El plan Freelancer</h2>
      <p>Con el plan Freelancer tus registros se sincronizan con nuestros servidores para que los veas en el panel web, en <a href="%(cloud)s">app.tuhoravale.com</a>. Ahí guardamos:</p>
      <ul>
        <li><b>Tu cuenta:</b> tu email. Si entrás con Google, también el identificador de tu cuenta de Google; no le pedimos a Google nada más. Si elegís una contraseña, guardamos solo su hash, nunca la contraseña.</li>
        <li><b>Tus registros:</b> nombre de la app, título de la ventana, sitio, duración y desde qué computadora. Si preferís que los títulos de ventana no salgan de tu computadora, agregá <code>titles = false</code> en la sección <code>[sync]</code> del archivo de configuración.</li>
        <li><b>Tus clientes y cobros:</b> los clientes que cargaste, sus reglas y lo que anotaste que te pagaron.</li>
        <li><b>Tus ajustes:</b> tus categorías y tu zona horaria.</li>
        <li><b>Tu suscripción:</b> el identificador que nos da Mercado Pago. El pago lo procesa Mercado Pago; nosotros no vemos ni guardamos los datos de tu tarjeta.</li>
      </ul>
      <p>Los servidores están en Amazon Web Services, en Estados Unidos. No vendemos tus datos ni los compartimos con nadie para publicidad. Los únicos terceros que intervienen son los que hacen funcionar el servicio: Amazon Web Services (alojamiento), Mercado Pago (cobro), Google (inicio de sesión, solo si lo elegís) y afipsdk.com (facturas de ARCA, solo si facturás desde el panel).</p>
      <p>Si no querés usar nuestros servidores, el servidor de sincronización es open source y lo podés alojar vos.</p>

      <h2>Si facturás en ARCA desde el panel</h2>
      <p>Facturar es opcional. Si lo usás, la conexión con ARCA pasa por <a href="https://afipsdk.com/">afipsdk.com</a>, un servicio de terceros, y guardamos:</p>
      <ul>
        <li><b>Tus datos fiscales:</b> CUIT, nombre o razón social, domicilio, condición frente al IVA, punto de venta y, si los cargás, tu número de Ingresos Brutos y tu inicio de actividades.</li>
        <li><b>Tu certificado de ARCA y su clave privada:</b> es lo que te identifica ante ARCA para facturar. Se guardan cifrados. Para emitir o consultar un comprobante se envían a afipsdk.com, que es quien habla con ARCA.</li>
        <li><b>Tus comprobantes:</b> a quién le facturaste (documento, nombre, domicilio y condición frente al IVA), el detalle, los importes y el CAE. Esos mismos datos pasan por afipsdk.com camino a ARCA.</li>
      </ul>
      <p><b>Tu clave fiscal no se guarda.</b> Si elegís conectar con tu clave fiscal, se usa una sola vez: viaja cifrada a afipsdk.com, que entra a ARCA para crear el certificado y autorizarlo a facturar, y se descarta. No queda en nuestra base ni en nuestros registros. Si preferís no escribirla, podés generar el certificado vos en ARCA y pegarlo en el panel. Lo que afipsdk.com hace con lo que recibe depende de su propia política.</p>
      <p>Al desconectar tu CUIT borramos el certificado y su clave de nuestros servidores. El certificado sigue existiendo en ARCA hasta que lo des de baja ahí, en «Administración de Certificados Digitales». Los comprobantes emitidos quedan en ARCA aunque borres tu cuenta: son documentos fiscales y no dependen de nosotros.</p>

      <h2>Si formás parte de un equipo</h2>
      <p>Quien lidera un equipo puede invitarte con un enlace. No se comparte nada hasta que aceptás: la invitación te muestra qué se comparte y recién al aceptar quien lidera el equipo empieza a ver tus datos. Guardamos a qué equipo pertenecés y desde cuándo.</p>
      <ul>
        <li><b>Qué ve quien lidera el equipo:</b> tu email, cuántas horas registró la app por día, a qué cliente del equipo corresponden, qué aplicaciones y qué sitios usaste (del sitio, solo el nombre: por ejemplo «github.com») y si estás trabajando ahora.</li>
        <li><b>Qué no ve:</b> los títulos de tus ventanas, las páginas exactas, tus propios clientes, tus cobros ni nada de lo que registraste antes de unirte.</li>
        <li><b>Cómo se reconoce el cliente:</b> con las palabras y los sitios que el equipo definió para cada cliente, que se buscan en tus registros. Quien lidera ve el resultado, es decir cuánto tiempo fue a cada cliente, y no el registro.</li>
      </ul>
      <p>Se comparte todo lo que la app registra mientras está andando, no solo el trabajo. Podés pausar el registro desde el ícono de la app y excluir apps o sitios, igual que siempre. Podés salir del equipo cuando quieras desde tu panel: desde ese momento quien lo lidera deja de ver tus horas, y tus registros siguen en tu cuenta.</p>
      <p>Si liderás un equipo, las personas que no cargaron clientes propios ven los nombres de tus clientes, para saber a cuál le dedicaron sus horas. Nunca ven lo que cada cliente te pagó.</p>

      <h2>Este sitio web</h2>
      <p>tuhoravale.com no usa cookies ni herramientas de seguimiento de terceros. El servidor guarda registros técnicos de acceso (dirección IP, página pedida y fecha) durante 30 días, para contar visitas y detectar errores. El panel web usa solo las cookies necesarias para iniciar y mantener tu sesión.</p>

      <h2>Tus datos son tuyos</h2>
      <p>Podés pedirnos una copia de tus datos, que los corrijamos o que borremos tu cuenta con todo lo que guardamos: <a href="%(contact)s">escribinos</a> y lo hacemos. Desde la app podés exportar tus registros a CSV cuando quieras.</p>
      <p>La Agencia de Acceso a la Información Pública, órgano de control de la Ley 25.326 de Protección de Datos Personales de la Argentina, atiende las denuncias y reclamos de quienes consideren afectados sus derechos.</p>

      <h2>Contacto</h2>
      <p>Por cualquier duda sobre privacidad, <a href="%(contact)s">escribinos desde malkadigital.com</a>.</p>""" % dict(repo=repo, cloud=cloud, contact=CONTACT)
    return ("privacidad/", "Privacidad · qué registra Tu Hora Vale y dónde queda",
            "Qué registra Tu Hora Vale, qué queda en tu computadora, qué se sincroniza con el plan Freelancer y cómo pedir que borremos tus datos.",
            article("Privacidad", updated, body))


def terms(repo, cloud, price, trial_days, updated):
    body = """      <p>Tu Hora Vale es un producto de MalkaDigital. Al usar la app o el panel web aceptás estas condiciones.</p>

      <h2>La app</h2>
      <p>La app de escritorio es gratis y open source, con <a href="%(repo)s/blob/main/LICENSE">licencia MIT</a>. Se ofrece tal como está, sin garantías: podés usarla, copiarla y modificarla en los términos de esa licencia.</p>

      <h2>El plan Freelancer</h2>
      <ul>
        <li><b>Prueba.</b> Tenés %(trial_days)d días para probarlo sin cargar una tarjeta.</li>
        <li><b>Precio.</b> $%(price)s pesos argentinos por mes. Si el precio cambia, te avisamos antes del cobro siguiente.</li>
        <li><b>Cobro.</b> Es una suscripción mensual que se cobra por Mercado Pago.</li>
        <li><b>Baja.</b> Cancelás cuando quieras desde tu cuenta de Mercado Pago o <a href="%(contact)s">escribiéndonos</a>. La baja corta los cobros siguientes; la app gratis sigue funcionando con tus datos.</li>
        <li><b>Arrepentimiento.</b> Tenés derecho a revocar la contratación dentro de los 10 días corridos desde que te suscribiste, sin dar motivos. <a href="%(contact)s">Escribinos</a> y te devolvemos lo cobrado.</li>
      </ul>

      <h2>Facturas de ARCA</h2>
      <p>Las facturas y notas de crédito que emitís desde el panel se emiten en ARCA a tu nombre, con tu CUIT y con los datos que cargaste. Sos responsable de que esos datos sean correctos y de que el tipo de comprobante corresponda a tu situación fiscal: ante la duda, consultá con tu contador. Un comprobante emitido no se puede borrar; se anula con una nota de crédito. La conexión con ARCA depende de ARCA y de afipsdk.com, así que puede no estar disponible en algún momento.</p>

      <h2>Equipos</h2>
      <p>Nadie entra a un equipo sin aceptarlo: cada persona lee qué se comparte antes de unirse y puede salir cuando quiera. Si liderás un equipo, sos responsable de invitar solo a personas que trabajan con vos, de contarles para qué vas a usar lo que ves y de cumplir las normas laborales y de protección de datos que te correspondan. Si sos parte de un equipo, tu cuenta sigue siendo tuya: al salir conservás tus registros.</p>

      <h2>Tu cuenta</h2>
      <p>Sos responsable de lo que pase con tu cuenta y de mantener en reserva tu contraseña. No uses el servicio para registrar la actividad de otra persona sin que lo sepa, ni para intentar entrar a datos que no son tuyos.</p>

      <h2>Qué podés esperar</h2>
      <p>Trabajamos para que el servicio esté disponible y los números sean correctos, pero no podemos garantizar que funcione sin interrupciones ni errores. Las horas y tarifas que muestra son información para que decidas mejor: no reemplazan a tu contador ni son asesoramiento impositivo.</p>

      <h2>Tus datos</h2>
      <p>Qué guardamos y cómo pedir que lo borremos está en <a href="../privacidad/">privacidad</a>.</p>

      <h2>Cambios y ley aplicable</h2>
      <p>Si cambiamos estas condiciones lo vamos a publicar en esta página con la fecha nueva. Se rigen por las leyes de la República Argentina.</p>""" % dict(
        repo=repo, price=price, trial_days=trial_days, contact=CONTACT)
    return ("terminos/", "Términos de uso de Tu Hora Vale",
            "Condiciones de uso de la app gratis y del plan Freelancer de Tu Hora Vale: prueba, precio, cobro, baja y arrepentimiento.",
            article("Términos de uso", updated, body))


def not_found():
    body = """    <section class="post-index">
      <h1>Esta página no existe</h1>
      <p class="section-lead">Puede que la dirección esté mal escrita o que la página se haya mudado. Desde acá llegás a todo:</p>
      <p><a class="btn" href="/">Ir al inicio</a> <a class="btn ghost" href="/descargar/">Descargar la app</a> <a class="btn ghost" href="/blog/">Leer el blog</a></p>
    </section>"""
    return ("404.html", "Página no encontrada · Tu Hora Vale", "La página que buscás no existe.", body)


def llms(site, repo, installer, command, cloud, trial_days, description, posts):
    lines = ["# Tu Hora Vale", "", "> " + description, "",
             "Tu Hora Vale es una app gratis y open source para Windows que registra sola en qué trabajás, separa las horas por cliente "
             "y las cruza con lo que cobrás para mostrar la tarifa real por hora. Hasta noviembre de 2026 se llamaba zman. La hace MalkaDigital.", "",
             "## Páginas", "",
             "- [Inicio](%s): qué hace, planes, preguntas frecuentes y demo" % site,
             "- [Descargar](%sdescargar/): comando de instalación, instalador para Windows y pasos" % site,
             "- [Privacidad](%sprivacidad/): qué se registra y dónde queda" % site,
             "- [Términos](%sterminos/): condiciones de la app y del plan Freelancer" % site,
             "- [Blog](%sblog/): guías para freelancers" % site, "",
             "## Blog", ""]
    lines += ["- [%s](%s%s): %s" % (p["title"], site, p["path"], p["description"]) for p in posts]
    lines += ["", "## Acciones", "",
              "- Instalar en Windows desde PowerShell: `%s`" % command,
              "- [Descargar el instalador para Windows](%s)" % installer,
              "- [Probar el plan Freelancer %d días gratis](%s/signup)" % (trial_days, cloud), "",
              "## Optional", "", "- [Código fuente en GitHub](%s)" % repo, ""]
    return "\n".join(lines)
