"""The pages of tuhoravale.com that are neither the landing nor the blog:
what the app is and how it works, the hourly rate calculator (its sums are
in site/calc.js), how to install, privacy, terms, the page for an address
that does not exist, and llms.txt. Used by build_site.py.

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
      <p>Cuando conectás Claude o ChatGPT, el asistente recibe totales: tiempo por categoría, por app, por sitio y por cliente. No recibe títulos de ventana ni lo que escribís en otras apps.</p>
      <p>Si usás los OKR por cliente, un asistente conectado en tu computadora también lee y anota tus objetivos, sus resultados clave, tus check-ins y tu plan del año (Metas). Y si conectás un repositorio de git a un cliente, lee las fechas y los títulos de sus commits, nunca el código. Un asistente conectado por internet ve y anota tus OKR y tus Metas solo si lo activás en tu panel, y nunca recibe los títulos de los commits.</p>
      <p>Lo que el asistente hace con esos datos depende de la empresa que lo ofrece y de su propia política.</p>

      <h2>El plan Freelancer</h2>
      <p>Con el plan Freelancer tus registros se sincronizan con nuestros servidores para que los veas en el panel web, en <a href="%(cloud)s">app.tuhoravale.com</a>. Ahí guardamos:</p>
      <ul>
        <li><b>Tu cuenta:</b> tu email. Si entrás con Google, también el identificador de tu cuenta de Google; no le pedimos a Google nada más. Si elegís una contraseña, guardamos solo su hash, nunca la contraseña.</li>
        <li><b>Tus registros:</b> nombre de la app, título de la ventana, sitio, duración y desde qué computadora. Si preferís que los títulos de ventana no salgan de tu computadora, agregá <code>titles = false</code> en la sección <code>[sync]</code> del archivo de configuración.</li>
        <li><b>Tus clientes y cobros:</b> los clientes que cargaste, sus reglas y lo que anotaste que te pagaron.</li>
        <li><b>Tus OKR:</b> los objetivos por cliente o por área de tu vida, sus resultados clave, tus check-ins, el puntaje de cada semana y cuántos commits hubo. También tu plan del año (Metas), si lo completás. Ahí podés escribir cosas personales, como metas espirituales o de salud: es optativo, lo usamos solo para mostrártelo y lo podés borrar; quien lidere tu equipo no lo ve, y tus asistentes solo si vos los conectás. Las carpetas de tus repositorios y los títulos de los commits no salen de tu computadora. Si preferís que los OKR y el plan tampoco salgan, agregá <code>okrs = false</code> en la sección <code>[sync]</code> del archivo de configuración.</li>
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
        <li><b>Los clientes que cargás para facturar:</b> nombre, documento, domicilio y condición frente al IVA, aunque no llegues a emitirles nada, y el precio por hora de la última factura que les hiciste.</li>
        <li><b>Tus comprobantes:</b> a quién le facturaste (documento, nombre, domicilio y condición frente al IVA), el detalle, los importes y el CAE. Esos mismos datos pasan por afipsdk.com camino a ARCA.</li>
      </ul>
      <p><b>Cuando ponés el CUIT de un cliente, lo consultamos en ARCA</b> a través de afipsdk.com, para completar su nombre, su domicilio y su condición frente al IVA. La respuesta queda hasta un día en la memoria del servidor. También podés escribir esos datos a mano.</p>
      <p><b>Tu clave fiscal no se guarda.</b> Si elegís conectar con tu clave fiscal, se usa una sola vez: viaja cifrada a afipsdk.com, que entra a ARCA para crear el certificado y autorizarlo a facturar y a consultar la constancia de inscripción de un CUIT, y se descarta. No queda en nuestra base ni en nuestros registros. Si preferís no escribirla, podés generar el certificado vos en ARCA y pegarlo en el panel. Lo que afipsdk.com hace con lo que recibe depende de su propia política.</p>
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


def how_it_works(repo, cloud, price, trial_days, updated):
    body = """      <p><b>Tu Hora Vale es una app gratis y open source para Windows que mide sola las horas que le dedicás a cada cliente y las cruza con lo que te pagó cada uno.</b> El resultado es un número que casi ningún freelancer tiene: cuánto ganás de verdad por hora con cada cliente.</p>
      <p>No hay cronómetros que prender ni planillas que completar. La app mira qué ventana tenés adelante, reconoce para quién es el trabajo y suma el tiempo sola.</p>

      <h2>El problema que resuelve</h2>
      <p>Un freelancer sabe cuánto cobra. Lo que no sabe es cuántas horas le llevó cobrarlo. Presupuestás diez horas, y entre mensajes, reuniones y correcciones terminan siendo veinte: ese cliente te paga la mitad de lo que creías y no te enterás, porque nadie anota los diez minutos de WhatsApp ni el cambio de las once de la noche.</p>
      <p>Los cronómetros no lo arreglan, porque dependen de que te acuerdes de prenderlos y de cambiarlos cada vez que saltás de un cliente a otro. Tu Hora Vale no depende de tu memoria.</p>

      <h2>Cómo funciona, en tres pasos</h2>
      <ol>
        <li><b>Registra sola.</b> La instalás y queda al lado del reloj de Windows. Mientras trabajás, anota qué app usás, el título de la ventana, el sitio abierto en el navegador y por cuánto tiempo. Si te alejás de la computadora, deja de contar.</li>
        <li><b>Reconoce al cliente.</b> Cargás cada cliente una sola vez, con algo que aparezca cuando trabajás para él: la carpeta del proyecto, su sitio web, una palabra del título de la ventana o una app. Desde ahí reparte el tiempo sola, también el que ya había registrado. Además te sugiere las carpetas de proyecto que vio y todavía no tienen cliente.</li>
        <li><b>Cruza las horas con lo que cobrás.</b> Anotás lo que te pagó cada cliente, en pesos, dólares o euros, y la app divide lo cobrado por las horas reales. Ahí aparece tu tarifa real por hora, cliente por cliente.</li>
      </ol>

      <h2>Qué ves</h2>
      <p>Una tabla como esta, con tus propios clientes. Los números de acá son un ejemplo:</p>
      <div class="table-wrap">
      <table>
        <tr><th>Cliente</th><th>Horas del mes</th><th>Cobrado</th><th>Tarifa real por hora</th></tr>
        <tr><th>Estudio Norte</th><td>9 h 30 m</td><td>$ 450.000</td><td>$ 47.368</td></tr>
        <tr><th>Café Rivera</th><td>22 h 10 m</td><td>$ 280.000</td><td>$ 12.632</td></tr>
        <tr><th>Acme</th><td>31 h</td><td>US$ 1.200</td><td>US$ 39</td></tr>
        <tr><th>Sin cliente</th><td>14 h 20 m</td><td></td><td></td></tr>
      </table>
      </div>
      <p>Con esa tabla se contestan las preguntas que importan: a quién subirle el precio, qué tipo de trabajo buscar más, cuánto pedir la próxima vez y cuánto tiempo se te va en tareas que nadie paga. Podés <a href="../demo/">tocar la demo</a> para verla funcionando, sin instalar nada.</p>

      <h2>Qué más hace</h2>
      <ul>
        <li><b>Te muestra a dónde se va el día:</b> tiempo por app, por sitio y por categoría, con un puntaje de productividad y tus bloques de foco.</li>
        <li><b>Bloquea lo que distrae:</b> sesiones de foco de 25, 50 o 90 minutos, límites diarios por sitio y horarios de trabajo, con la extensión de navegador. Cómo se usa está en <a href="../blog/bloquear-sitios-que-distraen-en-windows/">cómo bloquear sitios que distraen</a>.</li>
        <li><b>Te ordena las metas:</b> dónde estás, cuál es el próximo hito y qué hacer hoy, con un semáforo. Está en <a href="../metas-con-semaforo/">metas con semáforo</a>.</li>
        <li><b>Habla con tu asistente de IA:</b> conectás Claude o ChatGPT y le preguntás «¿cuánto gané por hora con este cliente?» o «¿en qué se me fue la semana?». También le podés decir que anote un cobro. El asistente recibe totales, nunca los títulos de tus ventanas. La configuración está en <a href="../blog/preguntarle-a-claude-por-tu-tiempo/">preguntale a Claude por tu semana</a>.</li>
        <li><b>Exporta a CSV</b> lo que registró, para armar un informe o llevarlo a una planilla.</li>
      </ul>

      <h2>Qué registra y qué no</h2>
      <ul>
        <li>Registra el nombre de la app, el título de la ventana, la dirección del sitio y la duración.</li>
        <li>No registra teclas, capturas de pantalla ni el contenido de las páginas, y saltea las ventanas privadas del navegador.</li>
        <li>Podés excluir cualquier app, ventana o sitio: lo excluido nunca se guarda.</li>
        <li>Sin cuenta, todo queda en un archivo en tu computadora y nosotros no recibimos nada.</li>
      </ul>
      <p>El detalle completo está en <a href="../privacidad/">privacidad</a>, y como el código es abierto, se puede comprobar en <a href="%(repo)s">GitHub</a>.</p>

      <h2>Para quién es</h2>
      <ul>
        <li><b>Freelancers y profesionales independientes</b> que trabajan en la computadora para varios clientes: desarrollo, diseño, redacción, marketing, contabilidad, consultoría.</li>
        <li><b>Agencias y estudios chicos</b> que quieren saber qué cliente les conviene.</li>
        <li>Cualquiera que quiera ver en qué se le va el día sin cargar nada a mano.</li>
      </ul>
      <p>No es para vos si tu trabajo pasa lejos de la computadora: una reunión presencial o una llamada por teléfono no quedan registradas. Y hoy funciona solo en Windows 10 y 11; macOS y Linux todavía no están soportados.</p>

      <h2>Cuánto cuesta</h2>
      <p><b>La app es gratis</b>, sin cuenta y sin límite de tiempo, con las horas por cliente y la tarifa por hora incluidas.</p>
      <p><b>El plan Freelancer</b> es opcional y cuesta $%(price)s pesos argentinos por mes: suma un panel web para ver tus números desde cualquier lado, el celular, varias computadoras y la conexión con ChatGPT y Claude en la web. Tiene <a href="%(cloud)s/signup">%(trial_days)d días de prueba sin tarjeta</a>.</p>

      <h2>Lo que todavía no hace</h2>
      <ul>
        <li>No hace facturas de exportación ni en otra moneda. Las que sí hace están en <a href="../factura-arca-desde-tus-horas/">factura de ARCA desde tus horas</a>.</li>
        <li>No separa por cliente los chats donde atendés a varios en la misma ventana, como WhatsApp Web: ese tiempo queda «sin cliente».</li>
        <li>No hay versión para macOS ni para Linux.</li>
      </ul>

      <h2>Quién la hace</h2>
      <p>Tu Hora Vale es un producto de <a href="https://malkadigital.com/">MalkaDigital</a>, un estudio de software de Argentina que hace sitios, apps y sistemas a medida. La usamos todos los días con nuestros propios clientes. Hasta noviembre de 2026 la app se llamaba ZMAN_OLD, y el código sigue publicado con ese nombre y licencia MIT.</p>

      <h2>Empezá hoy</h2>
      <p>Instalala, trabajá normal una semana y mirá la tabla. No hace falta cambiar nada de cómo trabajás.</p>
      <p><a class="btn" href="../descargar/">Descargar gratis para Windows</a> <a class="btn ghost" href="../calculadora-tarifa-freelance/">Calcular cuánto cobrar la hora</a></p>
      <p>Si querés leer más antes: <a href="../blog/cuanto-cobrar-la-hora-como-freelancer/">cuánto cobrar la hora como freelancer</a> y <a href="../blog/control-de-horas-por-cliente/">cómo llevar el control de horas por cliente</a>.</p>""" % dict(
        repo=repo, cloud=cloud, price=price, trial_days=trial_days)
    return ("como-funciona/", "Qué es Tu Hora Vale y cómo funciona",
            "Tu Hora Vale es una app gratis para Windows que mide sola las horas de cada cliente y te muestra cuánto ganás por hora con cada uno. Así funciona.",
            article("Qué es Tu Hora Vale y cómo funciona", updated, body))


def calculator(updated):
    body = """      <p><b>Completá tus datos y la calculadora te dice cuál es la tarifa mínima por hora que tenés que cobrar</b> para que te quede lo que querés ganar, después de gastos, impuestos, vacaciones y horas que no se facturan. Es gratis, no pide registro y nada de lo que escribís sale de tu navegador.</p>

      <form class="calc" id="calc" onsubmit="return false">
        <label><span>Moneda</span>
          <select name="currency"><option value="$">Pesos ($)</option><option value="US$">Dólares (US$)</option><option value="€">Euros (€)</option></select></label>
        <label><span>Cuánto querés que te quede por mes, en mano</span>
          <input name="net" type="number" inputmode="decimal" min="0" step="any" value="1500000"></label>
        <label><span>Gastos del trabajo por mes</span>
          <input name="costs" type="number" inputmode="decimal" min="0" step="any" value="200000">
          <small>Monotributo o autónomos, contador, programas, internet, equipo.</small></label>
        <label><span>Impuestos y comisiones sobre lo que facturás (%)</span>
          <input name="tax" type="number" inputmode="decimal" min="0" max="95" step="any" value="5">
          <small>Ingresos brutos, comisión de la plataforma de cobro, retenciones.</small></label>
        <label><span>Horas que trabajás por semana</span>
          <input name="hours" type="number" inputmode="decimal" min="0" max="168" step="any" value="40">
          <small>Todas: las que cobrás y las que no.</small></label>
        <label><span>Semanas que no trabajás por año</span>
          <input name="off" type="number" inputmode="decimal" min="0" max="52" step="any" value="6">
          <small>Vacaciones, feriados y días de enfermedad.</small></label>
        <label><span>De tus horas, cuántas son facturables (%)</span>
          <input name="billable" type="number" inputmode="decimal" min="1" max="100" step="any" value="60">
          <small>El resto se va en mensajes, reuniones, presupuestos y administración.</small></label>
        <label><span>Margen para imprevistos y meses flojos (%)</span>
          <input name="margin" type="number" inputmode="decimal" min="0" step="any" value="10"></label>
      </form>
      <noscript><p class="post-note">La calculadora necesita JavaScript. Más abajo está la fórmula para hacer la cuenta a mano.</p></noscript>

      <div class="calc-result" id="calc-result" aria-live="polite">
        <p class="stat"><b id="calc-rate">—</b> es tu tarifa mínima por hora</p>
        <div class="table-wrap">
        <table>
          <tr><th>Tenés que facturar por mes, en promedio</th><td id="calc-month">—</td></tr>
          <tr><th>Tenés que facturar por año</th><td id="calc-year">—</td></tr>
          <tr><th>Horas facturables por mes, en promedio</th><td id="calc-hours">—</td></tr>
          <tr><th>La cuenta rápida daría (lo que necesitás por mes ÷ cuatro semanas de trabajo)</th><td id="calc-naive">—</td></tr>
        </table>
        </div>
        <p class="calc-project"><label>Un proyecto de <input name="project" id="calc-project-hours" type="number" inputmode="decimal" min="0" step="any" value="20" aria-label="Horas del proyecto"> horas</label> no debería salir menos de <b id="calc-project">—</b>.</p>
      </div>
      <p><b>¿Y cuánto ganás hoy por hora con cada cliente?</b> Tu Hora Vale mide tus horas sola y las cruza con lo que te pagan.</p>
      <p><a class="btn" href="../descargar/">Descargar gratis para Windows</a> <a class="btn ghost" href="https://app.tuhoravale.com/signup">Probar el panel 15 días gratis</a></p>
      <p class="post-note">Los valores iniciales son un ejemplo para mostrar la cuenta, no un promedio de nada: cambialos por los tuyos. El resultado es un piso, no un precio de lista. Si el mercado paga más por lo que hacés, cobrá más.</p>

      <h2>Cómo se hace la cuenta</h2>
      <p class="formula">Tarifa por hora = lo que tenés que facturar en el año ÷ las horas que vas a poder cobrar</p>
      <ol>
        <li><b>Lo que necesitás por año.</b> Lo que querés que te quede por mes más los gastos del trabajo, por doce. Se multiplica por doce y no por once porque en vacaciones también comés.</li>
        <li><b>El margen.</b> Se suma un porcentaje para los meses flojos, el cliente que paga tarde y la computadora que se rompe.</li>
        <li><b>Impuestos y comisiones.</b> Lo que sale de cada factura antes de llegar a tu bolsillo. Se divide por lo que queda: si se va el 5%, dividís por 0,95.</li>
        <li><b>Las horas que vas a poder cobrar.</b> Horas por semana, por las semanas que trabajás, por el porcentaje que es facturable.</li>
      </ol>
      <p>Con los valores del ejemplo: ($ 1.500.000 + $ 200.000) × 12 = $ 20.400.000. Con 10% de margen, $ 22.440.000. Dividido 0,95, hay que facturar $ 23.621.053 por año. Las horas: 40 por semana × 46 semanas × 60% = 1.104 horas facturables. La tarifa mínima da $ 21.396 por hora.</p>

      <h2>El error de las 160 horas</h2>
      <p>La cuenta que hace casi todo el mundo es dividir lo que quiere ganar por 160 horas, que son las de un mes de oficina. En el ejemplo daría $ 10.625 la hora: la mitad de lo que hace falta. La diferencia sale de tres cosas que esa cuenta ignora: las semanas en que no trabajás, las horas que trabajás y no cobrás, y lo que se llevan los impuestos.</p>
      <p>Por eso la última fila de la tabla muestra el resultado de esa cuenta rápida con tus números. Si hoy cobrás algo parecido a eso, estás trabajando por bastante menos de lo que creés.</p>

      <h2>Qué poner en cada casillero</h2>
      <h3>Cuánto querés que te quede</h3>
      <p>Lo que querés tener disponible para vivir y ahorrar. Si venís de un trabajo en relación de dependencia, no alcanza con poner tu sueldo de bolsillo: un empleado también recibe aguinaldo, vacaciones pagas, obra social y aportes jubilatorios. Como independiente, todo eso sale de tu tarifa.</p>
      <h3>Gastos del trabajo</h3>
      <p>Todo lo que pagás para poder trabajar: el monotributo o autónomos, el contador, las licencias de programas, internet, el celular, el coworking y una parte del equipo. Una computadora que cuesta lo que cuesta y dura cuatro años es un gasto mensual, aunque la pagues una sola vez.</p>
      <h3>Horas facturables</h3>
      <p>Es el dato que más mueve el resultado y el que casi nadie conoce. De 40 horas de trabajo, una parte se va en contestar mensajes, reuniones, presupuestos que no salen, facturas y cobranzas. Si nunca lo mediste, 60% sirve como punto de partida, pero no es un dato: el tuyo puede ser 40% u 80%, y la tarifa cambia mucho entre uno y otro.</p>
      <p>Para tener tu número real, medí un mes. <a href="../como-funciona/">Tu Hora Vale</a> lo hace sola: registra tus horas, las reparte por cliente y te muestra cuántas quedaron sin cliente. En <a href="../blog/horas-facturables-y-no-facturables/">horas facturables y no facturables</a> está explicado cómo calcular el porcentaje.</p>

      <h2>Preguntas frecuentes</h2>
      <h3>¿Sirve si soy monotributista?</h3>
      <p>Sí. Poné la cuota mensual del monotributo en los gastos del trabajo. Tené en cuenta además que cada categoría tiene un tope de facturación anual: si la calculadora te dice que tenés que facturar más que el tope de tu categoría, vas a tener que recategorizarte, y la cuota nueva cambia la cuenta. Los valores vigentes están en <a href="https://www.arca.gob.ar/monotributo/categorias.asp">la tabla de categorías de ARCA</a>, que se actualiza dos veces por año.</p>
      <h3>¿Y si cobro en dólares?</h3>
      <p>Elegí dólares en la moneda y cargá todo en dólares, también los gastos. La cuenta es la misma.</p>
      <h3>¿Cada cuánto conviene rehacer la cuenta?</h3>
      <p>Cada vez que cambian tus gastos o tus horas, y si cobrás en pesos, cada pocos meses: con inflación, una tarifa que no se mueve es una tarifa que baja. En <a href="../blog/ajustar-tarifa-freelance-por-inflacion/">cómo ajustar tu tarifa por inflación</a> hay tres formas de hacerlo.</p>
      <h3>¿Cobro por hora o por proyecto?</h3>
      <p>La tarifa por hora es la base de las dos. Para un proyecto, multiplicá las horas que estimás por tu tarifa y sumá un margen por lo que no podés prever. La diferencia entre una forma y otra está en <a href="../blog/cobrar-por-hora-o-por-proyecto/">cobrar por hora o por proyecto</a>.</p>
      <h3>¿Cómo sé si el número que cobro hoy está bien?</h3>
      <p>Comparando esta tarifa mínima con tu tarifa real: lo que te pagó cada cliente dividido por todas las horas que te llevó. La cuenta está en <a href="../blog/cuanto-ganas-por-hora-como-freelancer/">cuánto ganás por hora como freelancer</a>.</p>

      <h2>Seguí leyendo</h2>
      <ul>
        <li><a href="../blog/cuanto-cobrar-la-hora-como-freelancer/">Cuánto cobrar la hora como freelancer: la cuenta completa</a></li>
        <li><a href="../blog/como-presupuestar-un-proyecto-freelance/">Cómo presupuestar un proyecto sin quedarte corto</a></li>
        <li><a href="../blog/como-subirle-el-precio-a-un-cliente/">Cómo subirle el precio a un cliente, con mensajes de ejemplo</a></li>
      </ul>
      <script src="../calc.js" defer></script>"""
    return ("calculadora-tarifa-freelance/", "Calculadora de tarifa por hora para freelancers",
            "Calculá cuánto cobrar la hora como freelancer: lo que querés ganar, tus gastos, tus vacaciones y tus horas facturables. Gratis y sin registrarte.",
            article("Calculadora de tarifa por hora para freelancers", updated, body))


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
             "- [Cómo funciona](%scomo-funciona/): qué es la app, para quién es, qué registra y cuánto cuesta" % site,
             "- [Registro de horas automático](%sregistro-de-horas-automatico/)" % site,
             "- [Rentabilidad por cliente](%srentabilidad-por-cliente/)" % site,
             "- [Metas con semáforo](%smetas-con-semaforo/)" % site,
             "- [Conectar Claude y ChatGPT](%sconectar-claude-con-tus-horas/)" % site,
             "- [Factura de ARCA desde tus horas](%sfactura-arca-desde-tus-horas/)" % site,
             "- [Calculadora de tarifa por hora](%scalculadora-tarifa-freelance/): cuánto cobrar la hora como freelancer, con la fórmula" % site,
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
