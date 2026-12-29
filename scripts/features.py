"""The pages of tuhoravale.com about one thing the app does each. Used by
build_site.py; see pages.py for the rest.

What a page says the app does is what README.es.md says it does. The page
about invoices is only built once invoicing is open to every account.
"""
from html import escape

UPDATED = "2026-12-29"


def picture(name, sizes, alt):
    return '<figure class="shot"><img src="../img/%s.webp" width="%d" height="%d" loading="lazy" alt="%s"><figcaption>Pantalla con datos inventados.</figcaption></figure>' % (
        (name,) + sizes[name] + (escape(alt, quote=True),))


def questions(items):
    return "\n".join("      <h3>%s</h3>\n      <p>%s</p>" % item for item in items)


def tracking(sizes):
    return ("registro-de-horas-automatico/", "Registro de horas automático para Windows",
            "Registrá tus horas de trabajo sin cronómetro: la app mide qué usás, separa el tiempo por cliente y deja de contar cuando te alejás. Gratis, para Windows.",
            """      <p><b>Tu Hora Vale anota tus horas de trabajo sin que toques nada.</b> Queda al lado del reloj de Windows, ve qué ventana tenés adelante y suma el tiempo a la app, al sitio y al cliente que corresponden.</p>
      """ + picture("actividad", sizes, "Actividad de un día hora por hora, con un color por tipo de trabajo") + """

      <h2>Cómo registra</h2>
      <ol>
        <li><b>Mira la ventana activa.</b> Guarda el nombre de la app, el título de la ventana, la dirección del sitio y cuánto duró.</li>
        <li><b>Se detiene cuando te vas.</b> Si pasan tres minutos sin que toques el teclado ni el mouse, deja de contar. Ese tiempo se puede cambiar.</li>
        <li><b>Ordena sola.</b> Separa desarrollo, trabajo, comunicación y entretenimiento. Si algo quedó en el lugar equivocado, lo movés una vez y se corrige todo tu historial.</li>
      </ol>

      <h2>Qué podés ver</h2>
      <ul>
        <li>Cuántas horas trabajaste en el día y en la semana.</li>
        <li>Qué apps y qué sitios se llevaron ese tiempo.</li>
        <li>Tus bloques de foco, de 25 minutos o más, y qué los cortó.</li>
        <li>Cuántas horas fueron para <a href="../rentabilidad-por-cliente/">cada cliente</a>.</li>
      </ul>
      <p>También podés exportar el día o la semana a CSV, para abrirlo en una planilla.</p>

      <h2>Bloquear lo que distrae</h2>
      <p>Elegís 25, 50 o 90 minutos y los sitios que distraen quedan bloqueados. También podés poner límites por día, como «YouTube, 30 minutos», u horarios. Para bloquear hace falta la extensión de navegador; para registrar, no. Los pasos están en <a href="../blog/bloquear-sitios-que-distraen-en-windows/">cómo bloquear sitios que distraen</a>.</p>

      <h2>Preguntas frecuentes</h2>
""" + questions([
                ("¿Registra lo que escribo o saca capturas?", "No. No registra teclas, capturas de pantalla ni el contenido de las páginas, y saltea las ventanas privadas del navegador. Podés excluir cualquier app o sitio."),
                ("¿Dónde quedan mis datos?", 'En un archivo en tu computadora. Solo salen de ahí si creás una cuenta y conectás la app. El detalle está en <a href="../privacidad/">privacidad</a>.'),
                ("¿Cuenta las reuniones?", "Las videollamadas cuentan mientras la ventana está adelante y hay actividad en la compu. Una reunión en persona o un llamado por teléfono no quedan registrados."),
                ("¿Funciona en Mac?", "Todavía no. Funciona en Windows 10 y 11."),
            ]))


def profitability(sizes):
    return ("rentabilidad-por-cliente/", "Rentabilidad por cliente: cuánto te deja cada hora",
            "Mirá cuánto ganás de verdad por hora con cada cliente. Tu Hora Vale cruza las horas registradas con lo que te pagaron, en pesos, dólares o euros.",
            """      <p><b>El cliente que más paga no siempre es el que más te deja.</b> Tu Hora Vale divide lo que te pagó cada uno por las horas que de verdad le dedicaste, y te muestra tu tarifa real.</p>
      """ + picture("clientes", sizes, "Tabla de clientes con las horas del mes, lo cobrado y lo ganado por hora") + """

      <h2>Un ejemplo</h2>
      <p>En la pantalla de arriba, Café Rivera pagó $ 280.000 por 22 h 10 min: son <b>$ 12.632 por hora</b>. Estudio Norte pagó $ 450.000 por 9 h 30 min: son <b>$ 47.368 por hora</b>. Con ese dato ya sabés a quién subirle el precio.</p>

      <h2>Cómo se calcula</h2>
      <ol>
        <li><b>Cargás tus clientes, una sola vez.</b> Con algo que aparezca cuando trabajás para cada uno: la carpeta del proyecto, su sitio, una palabra o una app.</li>
        <li><b>La app reparte las horas.</b> También las que ya había registrado antes de que cargues al cliente.</li>
        <li><b>Anotás lo que te pagaron.</b> En pesos, dólares o euros. La app divide lo cobrado en el mes por las horas de ese mes.</li>
      </ol>

      <h2>Para qué te sirve</h2>
      <ul>
        <li><b>Subir un precio con un número en la mano.</b> Hay mensajes de ejemplo en <a href="../blog/como-subirle-el-precio-a-un-cliente/">cómo subirle el precio a un cliente</a>.</li>
        <li><b>Presupuestar mejor.</b> Sabés cuántas horas te llevó el último trabajo parecido.</li>
        <li><b>Saber cuánto cobrar.</b> Compará tu tarifa real con la que te da la <a href="../calculadora-tarifa-freelance/">calculadora de tarifa por hora</a>.</li>
      </ul>

      <h2>Preguntas frecuentes</h2>
""" + questions([
                ("¿Y si trabajo para varios clientes en la misma app?", "Los separa si en la ventana aparece algo distinto de cada uno, como la carpeta o el nombre. Los chats donde atendés a varios, como WhatsApp Web, quedan «sin cliente»."),
                ("¿Convierte dólares a pesos?", "No. Muestra cada moneda por separado, para no inventar un tipo de cambio."),
                ("¿Es gratis?", "Sí. Las horas por cliente y la tarifa por hora están en la app gratis. El plan Freelancer te las muestra también en la web y en el celular."),
            ]))


def goals(sizes):
    return ("metas-con-semaforo/", "Metas del año con semáforo y próximo paso",
            "Una app para tus metas de plata, trabajo y vida personal: dónde estás, cuál es el próximo hito y qué hacer hoy. Verde, amarillo o rojo según cómo venís.",
            """      <p><b>Una meta sirve si sabés qué hacer hoy para acercarte.</b> En Tu Hora Vale cada meta muestra dónde estás, cuál es el próximo hito y cuál es el próximo paso.</p>
      """ + picture("semaforo", sizes, "Dos metas de trabajo en amarillo, con el avance de hoy, el próximo hito y el próximo paso") + """

      <h2>El semáforo</h2>
      <ul>
        <li><b>Verde, voy bien.</b> Seguí así.</li>
        <li><b>Amarillo, poner más fuerza.</b> Venís un poco atrasado.</li>
        <li><b>Rojo, cambiar la meta.</b> Venís muy atrasado: conviene ajustarla.</li>
      </ul>
      <p>El color compara tu avance con el tiempo que ya pasó. Al principio de cada período todas arrancan en verde.</p>

      <h2>Cómo se arma una meta</h2>
      <ol>
        <li><b>Escribís qué querés lograr.</b> Puede ser de un cliente o de tu vida: plata, proyectos, salud, familia, aprender, descanso o lo espiritual.</li>
        <li><b>Le ponés un número.</b> Por ejemplo, ganar $ 60.000 por hora. Lo que te paga un cliente y lo que ganás por hora se miden solos.</li>
        <li><b>Anotás los pasos.</b> El primero que falta aparece en «Para hacer hoy».</li>
        <li><b>La revisás una vez por semana.</b> Actualizás los números que no se miden solos.</li>
      </ol>
      <p>Es el método de los OKR (objetivos y resultados clave), sin la parte complicada. Podés <a href="../demo/metas.html?lang=es">tocar la demo de metas</a> sin crear una cuenta.</p>

      <h2>Preguntas frecuentes</h2>
""" + questions([
                ("¿Me ayuda a pensar las metas?", "Sí. Hay una guía de cuatro pasos para planificar el año. Si conectás Claude, también te puede llevar paso a paso y hacer la revisión con vos."),
                ("¿Puedo verlas en el celular?", "Sí, desde el panel web, con el plan Freelancer."),
                ("¿Están en la app gratis?", "Sí, las metas están en la app de escritorio. La pantalla con «Para hacer hoy» y estos colores ya está en el panel web, y llega a la app con la próxima versión."),
                ("¿Mis metas las ve alguien más?", "Un asistente conectado por la web las ve solo si lo activás. Si usás la app sin cuenta, quedan en tu computadora."),
            ]))


def assistants(sizes):
    return ("conectar-claude-con-tus-horas/", "Conectar Claude y ChatGPT con tus horas de trabajo",
            "Preguntale a Claude o a ChatGPT cuánto trabajaste, con qué cliente ganás más y cómo venís con tus metas. Cómo conectarlos con Tu Hora Vale, paso a paso.",
            """      <p><b>Tu Hora Vale le da a tu asistente los números de tu trabajo.</b> En vez de buscar en una pantalla, le preguntás y te contesta con tus datos.</p>

      <h2>Qué le podés pedir</h2>
      <ul>
        <li>«¿En qué se me fue la semana?»</li>
        <li>«¿Cuánto gané por hora con cada cliente este mes?»</li>
        <li>«Compará esta semana con la anterior.»</li>
        <li>«Anotá que Estudio Norte me pagó 150.000 pesos.»</li>
        <li>«¿Cómo vengo con mis metas?»</li>
      </ul>

      <h2>Claude en tu computadora</h2>
      <ol>
        <li><b>Instalá Tu Hora Vale</b> desde <a href="../descargar/">la página de descarga</a>.</li>
        <li><b>Abrí la app y tocá «Conectar».</b> Elegí Claude Desktop.</li>
        <li><b>Reiniciá Claude Desktop</b> y hacele la primera pregunta.</li>
      </ol>
      <p>Es gratis y no pide cuenta de Tu Hora Vale. En el mismo lugar está el comando para Claude Code.</p>

      <h2>ChatGPT, o Claude en la web</h2>
      <ol>
        <li><b><a href="https://app.tuhoravale.com/signup">Creá tu cuenta</a></b> y conectá la app con ella.</li>
        <li><b>Copiá la dirección</b> que te muestra la app en «Conectar».</li>
        <li><b>Agregala en tu asistente</b> como conector personalizado y entrá con tu email y contraseña.</li>
      </ol>
      <p>Esto va con el plan Freelancer. Que tu asistente acepte conectores personalizados depende de él y del plan que tengas ahí.</p>

      <h2>Qué recibe y qué no</h2>
      <p>Recibe totales: horas por cliente, por app, por sitio y por categoría. <b>Nunca recibe los títulos de tus ventanas.</b> Tus metas las ve por la web solo si lo activás.</p>

      <p>Hay más preguntas de ejemplo en <a href="../blog/preguntarle-a-claude-por-tu-tiempo/">preguntale a Claude por tu semana</a>.</p>""")


def invoices(sizes):
    return ("factura-arca-desde-tus-horas/", "Factura electrónica de ARCA desde tus horas",
            "Hacé tu factura A, B o C de ARCA a partir de las horas que trabajaste para cada cliente, con CAE y código QR. Para monotributistas y responsables inscriptos.",
            """      <p><b>Elegís el cliente y el mes, ponés tu precio por hora y la factura se arma con las horas registradas.</b> La revisás, la emitís y ARCA devuelve el CAE.</p>

      <h2>Se conecta una sola vez</h2>
      <ol>
        <li><b>Cargás tus datos fiscales</b>, como figuran en tu constancia de inscripción.</li>
        <li><b>Conectás tu CUIT con ARCA.</b> Con tu clave fiscal, que se usa en el momento y no se guarda, o con un certificado que generes vos.</li>
        <li><b>Elegís el punto de venta.</b> Tiene que ser uno para facturar desde un sistema; los de «Comprobantes en línea» no sirven. Si no tenés, la pantalla te explica cómo crearlo en ARCA.</li>
      </ol>

      <h2>Qué comprobantes hace</h2>
      <ul>
        <li>Factura C, para monotributistas.</li>
        <li>Factura A y B, para responsables inscriptos.</li>
        <li>Notas de crédito por el total, para anular una factura.</li>
      </ul>
      <p>Cada comprobante lleva CAE y código QR, y lo podés imprimir o guardar en PDF. Hay un modo de prueba para practicar sin valor fiscal.</p>

      <h2>Qué no hace todavía</h2>
      <p>No hace facturas de exportación (E), facturas en otra moneda, factura de crédito MiPyME, notas de débito ni notas de crédito parciales.</p>
      <p><b>Va con el plan Freelancer, y por ahora hay cupo limitado para conectar CUIT.</b> Si te interesa sobre todo por esto, <a href="https://malkadigital.com/#contacto">escribinos</a> antes de suscribirte.</p>
      <p>Ante una duda impositiva, consultá con tu contador.</p>""")


def every(sizes, invoicing):
    return [make(sizes) for make in (tracking, profitability, goals, assistants) + ((invoices,) if invoicing else ())]
