"""The two short CVs have independent editorial priorities."""
from layout import link, NAME, GRAY
from xml.sax.saxutils import escape


def banner(d):
    return d.t('CISPA   /   Google PhD Fellow 2026   /   Saarbrücken, Germany',
               'CISPA   /   Google PhD Fellow 2026   /   Saarbrücken, Alemania')


def focus(d):
    return d.t(
        'I use <b>executable specifications</b> to generate tests and check the results. The same rules can tell me how to create a digital certificate and when a program should reject it.',
        'Uso <b>especificaciones ejecutables</b> para generar pruebas y comprobar los resultados. Las mismas reglas me dicen cómo crear un certificado digital y cuándo debería rechazarlo un programa.')


def receiver(d):
    return d.t(
        'We sent <b>100 messages</b> generated with Fandango to a satellite navigation receiver. It accepted every valid message and rejected every invalid one in that run.',
        'Enviamos <b>100 mensajes</b> generados con Fandango a un receptor de navegación por satélite. En esa prueba aceptó todos los mensajes válidos y rechazó todos los inválidos.')


def xml_testing(d):
    return d.t(
        'We generated tests for XML injection from web service specifications, checking whether services distinguish user data from message structure.',
        'A partir de la descripción de un servicio web generamos pruebas de inyección de XML para comprobar si distingue los datos del usuario de la estructura del mensaje.')


def impact(d,data):
    n=data['counts']
    return d.t(
        f"I submitted reports and patches for <b>{n['issues']} issues across {n['projects']} open-source projects</b>. Of the {n['resolved']} resolved issues, I fixed {n['mine']} and maintainers fixed {n['reported']} after my reports.",
        f"Envié informes y parches sobre <b>{n['issues']} incidencias en {n['projects']} proyectos de software libre</b>. De las {n['resolved']} resueltas, corregí {n['mine']} y los responsables de los proyectos corrigieron {n['reported']} tras mis avisos.")


def agent_specs(d, left=111):
    t=d.t
    d.row(t('Format rules','Reglas de formato'),t(
        'We asked language models to write reusable rules for generating files. Across <b>182 formats</b>, the methods in our study uncovered <b>51 bugs in 27 OSS-Fuzz projects</b>.',
        'Pedimos a modelos de lenguaje que escribieran reglas para generar archivos. En un estudio de <b>182 formatos</b>, los métodos que probamos revelaron <b>51 fallos en 27 proyectos de OSS-Fuzz</b>.'),
        url=d.site('/#ai'),left=left)


def agent_tests(d, left=111):
    t=d.t
    d.row(t('Test agent','Agente de pruebas'),t(
        'Marius Smytzek and I built an agent that ranks tests generated from bug reports. It scored <b>83.7%</b> on SWT-bench Lite.',
        'Marius Smytzek y yo diseñamos un agente que puntúa pruebas generadas a partir de informes de fallos. Obtuvo un <b>83,7 %</b> en SWT-bench Lite.'),
        url=d.site('/#ai'),left=left)


def byline(p):
    def short(name):
        if name == NAME:
            return '<b>J. A. Zamudio Amaya</b>'
        if name == 'José A. Zamudio':
            return '<b>J. A. Zamudio</b>'
        parts=name.split()
        return ' '.join(n[0]+'.' for n in parts[:-1])+' '+escape(parts[-1])
    return ', '.join(short(name) for name in p['authors'].split(', '))


def reach(d, data):
    n=data['downloads']['count']
    return link(d.t(f'{n:,} PyPI downloads',f'{n:,} descargas en PyPI'.replace(',',' ')),d.site('/impact/#software-reach'))


def degree(d):
    return d.t(
        '<b>University of Seville</b> · MSc (2023) and BSc (2022) in Software Engineering. Both theses earned the highest distinction.',
        '<b>Universidad de Sevilla</b> · Máster (2023) y grado (2022) en Ingeniería del Software. Matrícula de honor en ambos trabajos de fin de estudios.')


def throughput(d):
    return d.t(
        'Built Fandango’s search algorithm to generate tests from Python checks. Across five benchmarks, Fandango produced <b>29 to 1,355 times</b> as many accepted inputs per second as ISLa.',
        'Diseñé el algoritmo de búsqueda de Fandango para generar pruebas con reglas de Python. En cinco pruebas comparativas, la tasa de entradas aceptadas por segundo fue <b>entre 29 y 1355 veces</b> la de ISLa.')


def selection(d):
    return d.t(
        'Targeted individual features with Compás. Across ten formats, the mean share of files that reached the intended code rose <b>from 26% to 100%</b>.',
        'Probamos características concretas con Compás. En diez formatos, la proporción media de archivos que ejecutaron el código de interés pasó <b>del 26 % al 100 %</b>.')


def integration(d):
    return d.t(
        'Tested my proposed opt-in integration of Tablao with Fandango. It generated valid inputs for <b>all 159 Fanbase specifications</b> while keeping the existing algorithm as the default.',
        'Probé mi propuesta de integrar Tablao en Fandango como opción. Generó entradas válidas con <b>las 159 especificaciones de Fanbase</b> y conservó el algoritmo anterior por defecto.')


def latency(d):
    return d.t(
        'Reported a quadratic slowdown in <b>parse5</b>. After maintainers fixed it in 8.1.1, parsing the same 391 KB HTML file took <b>39 milliseconds instead of 23.7 seconds</b>.',
        'Avisé de un problema de coste cuadrático en <b>parse5</b>. Tras la corrección del equipo en la versión 8.1.1, el tiempo de análisis del mismo archivo HTML de 391 kB pasó <b>de 23,7 segundos a 39 milisegundos</b>.')


def research(d,data):
    t=d.t
    papers={p['id']:p for p in data['publications'] if p.get('id')}
    def record(key, result):
        p=papers[key]
        venue=p['venue']+' '+p['year']
        if p.get('accepted'):
            venue+=t(' · Accepted',' · Aceptado')
        d.body(link(venue,d.site('/research/#'+key))+'  /  '+link(p['title'],p['url'],'#111110'),size=10.65,weight=1.1)
        d.body(byline(p),size=9.6,color=GRAY,gap=1,weight=.25)
        d.result(result)
    d.start(banner(d),first=True)
    d.section(t('Software testing and security','Pruebas de software y seguridad'),t('Research','Investigación'),d.site('/#questions'))
    d.body(t(
        'A file can have the right structure and still fail the first check. I turn those checks into rules that generate tests and reveal when software accepts data it should reject.',
        'Un archivo bien formado puede fallar en la primera comprobación. Convierto esas comprobaciones en reglas para generar pruebas y detectar cuándo un programa acepta datos que debería rechazar.'),size=11.35)
    d.body(t(
        'I created <b>Fandango</b> and lead its development. We use it to test embedded systems in research collaborations with Bosch and Volkswagen.',
        'Creé <b>Fandango</b> y dirijo su desarrollo. Lo usamos para probar sistemas empotrados en proyectos de investigación con Bosch y Volkswagen.'))
    d.result(t(
        'Generated grammars for <b>2,043 of 2,048 APIs</b> by extracting rules from documentation with a language model. Our '+link('DoGFuzz preprint',d.site('/research/#dogfuzz'))+' describes how one test exposed a TensorFlow error.',
        'Generamos gramáticas para <b>2043 de las 2048 API</b> con reglas extraídas de la documentación. En el '+link('preprint de DoGFuzz',d.site('/research/#dogfuzz'))+' describimos cómo una prueba reveló un error en TensorFlow.'))
    d.section(t('Selected publications','Publicaciones seleccionadas'),t('All publications','Todas las publicaciones'),d.site('/research/#papers'))
    record('fandango',throughput(d))
    record('compas',selection(d))
    record('tablao',t(
        'Tested feature combinations with Tablao. Across eight formats, mean branch coverage improved <b>59.8%</b> over the better of Fandango and Peach per format at the same valid-input budget. We found <b>93 bugs and 14 vulnerabilities</b> in file readers.',
        'Probamos combinaciones de características con Tablao. Con el mismo límite de archivos válidos cubrimos de media un <b>59,8 % más de ramas</b> que el mejor resultado de Fandango y Peach en cada uno de ocho formatos. Encontramos <b>93 fallos y 14 vulnerabilidades</b>.'))
    record('fancert',t(
        'Compared X.509 certificate validation across <b>three libraries</b> with FanCert and uncovered a vulnerability in GnuTLS.',
        'Comparamos con FanCert la validación de certificados X.509 en <b>tres bibliotecas</b> y descubrimos una vulnerabilidad en GnuTLS.'))
    d.section(t('Doctoral research and funding','Doctorado y financiación'),t('Fellowship','Beca'),d.site('/impact/#funding'))
    d.body(t(
        '<b>PhD in Computer Science</b> · CISPA and Saarland University, October 2023 to present. Systems security with Andreas Zeller. Expected completion in November 2027.',
        '<b>Doctorado en Informática</b> · CISPA y Universidad del Sarre desde octubre de 2023. Seguridad de sistemas con Andreas Zeller. Fin previsto en noviembre de 2027.'))
    d.body(t(
        '<b>Google PhD Fellowship 2026</b> · Software Engineering and Programming Languages. USD 70,000 per year for two years.',
        '<b>Google PhD Fellowship 2026</b> · Ingeniería del software y lenguajes de programación. Financiación de 70 000 dólares al año durante dos años.'))
    d.end()


def research_more(d,data):
    t=d.t
    d.start(t('Research systems and experience','Sistemas y experiencia investigadora'))
    d.section(t('AI for software testing','IA y pruebas de software'),t('Studies and results','Estudios y resultados'),d.site('/#ai'))
    agent_specs(d)
    agent_tests(d)
    d.section(t('Systems and benchmarks','Sistemas y experimentos'),t('Projects','Proyectos'),d.site('/projects/'))
    d.row('Fandango', t(
        f'I lead development with Andreas Zeller and seven other PhD researchers. The package recorded {reach(d,data)} through 29 December 2026, including repeat and automated downloads.',
        f'Dirijo el desarrollo con Andreas Zeller y otros siete doctorandos. Hasta el 29 de diciembre de 2026 Fandango acumuló {reach(d,data)}, incluidas las repetidas y automáticas.'),url=d.site('/about/#building-fandango'))
    d.row('Fanbase',t(
        'I built a versioned registry so researchers can repeat experiments with the same specifications. My proposed integration of Tablao with Fandango generated valid files for all <b>159 specifications</b>.',
        'Creé un registro con versiones para poder repetir experimentos con las mismas reglas. Mi propuesta de integrar Tablao en Fandango generó archivos válidos con las <b>159 especificaciones</b>.'),url=d.site('/blog/maintaining-fandango/'))
    d.row('LightFTP',t(
        'We generated client-server conversations with Fandango. Tests covered <b>80.3% of statements</b> in about 13.5 minutes.',
        'Con Fandango generamos conversaciones entre cliente y servidor. Cubrimos el <b>80,3 % de las instrucciones</b> en unos 13,5 minutos.'),'Preprint',d.site('/research/#protocols'))
    d.row('Fandango-RS',t(
        'We generated an average of <b>877 valid programs</b> in just over a minute to test compilers using a subset of C.',
        'Para probar compiladores generamos una media de <b>877 programas válidos</b> en un subconjunto de C en poco más de un minuto.'),'Preprint',d.site('/research/#fandango-rs'))
    d.section(t('Open-source impact','Impacto en el software libre'),t('Reports and fixes','Informes y parches'),d.site('/impact/#fixes'))
    d.body(impact(d,data))
    d.body(t('Credited in <b>nine public security advisories</b>, including four CVEs. I reported and fixed the stack overflow in lopdf.',
             'Figuro en <b>nueve avisos de seguridad</b>, entre ellos cuatro CVE. Informé de un desbordamiento de pila en lopdf y lo corregí.'))
    d.section(t('Experience and education','Experiencia y formación'),t('Academic record','Trayectoria'),d.site('/about/#path-title'))
    d.row(t('Sep - Dec 2025','Sep - dic 2025'),t(
        '<b>Max Planck Institute for Security and Privacy</b> · Visiting researcher in Bochum with Marcel Böhme. Our work on feature frequency led to Compás.',
        '<b>Max Planck Institute for Security and Privacy</b> · Investigador visitante en Bochum con Marcel Böhme. De este trabajo sobre la frecuencia de las características nació Compás.'))
    d.row('2018 - 2023',degree(d))
    d.row(t('Supervision','Dirección'),t(
        'Supervised <b>seven theses</b> at Saarland University. One led to an ISSTA 2025 paper.',
        'He dirigido <b>siete trabajos</b> en la Universidad del Sarre. Uno dio lugar a un artículo en ISSTA 2025.'),url=d.site('/about/#teaching'))
    d.row(t('Tutorials','Tutoriales'),t(
        'Co-taught a hands-on Fandango tutorial at FSE 2026. A second tutorial on generating specifications with language models is scheduled for ICSE 2027.',
        'Impartí con mis coautores un tutorial de Fandango en FSE 2026. En ICSE 2027 está previsto otro sobre la generación de especificaciones con modelos de lenguaje.'),url=d.site('/research/#tutorials'))
    d.end()


def engineering(d,data):
    t=d.t
    d.start(t('Developer tools, testing and security   /   Saarbrücken, Germany',
              'Herramientas de desarrollo y seguridad   /   Saarbrücken, Alemania'),True)
    d.section(t('Open-source engineering','Ingeniería de software libre'),'Google PhD Fellow 2026',d.site('/impact/#funding'))
    d.body(t(
        f'I created <b>Fandango</b> and lead its development. The test generator recorded {reach(d,data)} through 29 December 2026, including repeat and automated downloads. We use it to test embedded systems in research collaborations with Bosch and Volkswagen.',
        f'Creé <b>Fandango</b> y dirijo su desarrollo. Hasta el 29 de diciembre de 2026 registró {reach(d,data)}, incluidas las automáticas y repetidas. Lo usamos para probar sistemas empotrados en proyectos de investigación con Bosch y Volkswagen.'),size=11.1)
    d.body(impact(d,data))
    d.section(t('Experience','Experiencia'),t('Building Fandango','Desarrollo de Fandango'),d.site('/about/#building-fandango'))
    d.body(t('<b>CISPA · Doctoral researcher</b>   /   October 2023 to present',
             '<b>CISPA · Investigador predoctoral</b>   /   Desde octubre de 2023'),size=11)
    d.body(t(
        'I work with Andreas Zeller and seven other PhD researchers. I review changes, investigate bug reports and prepare releases.',
        'Trabajo con Andreas Zeller y otros siete doctorandos. Reviso cambios, investigo los fallos que nos comunican y preparo nuevas versiones.'))
    d.result(throughput(d).replace('Fandango',link('Fandango',d.site('/research/#fandango')),1))
    d.result(integration(d).replace('Tablao',link('Tablao',d.site('/blog/maintaining-fandango/')),1))
    d.result(t(
        'Added a conformance suite for '+link('FlamaPy',d.site('/impact/?status=mine&project=FlamaPy#records'))+' that checks the Z3 backend for regressions against <b>15 manually verified models</b>.',
        'Añadí pruebas de conformidad a '+link('FlamaPy',d.site('/impact/?status=mine&project=FlamaPy#records'))+' para detectar regresiones en el módulo Z3 con <b>15 modelos verificados a mano</b>.'))
    d.section(t('Bug fixes and security','Corrección de fallos y seguridad'),t('Public record','Registro público'),d.site('/impact/#fixes'))
    d.result(t(
        'Fixed a <b>16-bit integer overflow</b> in '+link('TensorFlow',d.site('/impact/?status=mine&project=TensorFlow#records'))+'’s GatherNd operation. The merged patch rejects index counts that exceed the kernel type’s range.',
        'Corregí un <b>desbordamiento de enteros de 16 bits</b> en GatherNd de '+link('TensorFlow',d.site('/impact/?status=mine&project=TensorFlow#records'))+'. El parche integrado rechaza cantidades de índices que el tipo de datos no puede representar.'))
    d.result(t(
        'Restored 16-bit BMP decoding on <b>two '+link('OpenCV',d.site('/impact/?status=mine&project=OpenCV#records'))+' release branches</b>, 4.x and 5.x. Both patches merged.',
        'Restauré la lectura de archivos BMP de 16 bits en <b>dos ramas de '+link('OpenCV',d.site('/impact/?status=mine&project=OpenCV#records'))+'</b>, 4.x y 5.x. Se integraron ambos parches.'))
    d.result(latency(d).replace('<b>parse5</b>',link('parse5',d.site('/impact/?status=maintainers&project=parse5#records'))))
    d.result(t(
        'Reported security flaws credited in <b>nine advisories, including four CVEs</b>. I also fixed the stack overflow in lopdf by limiting PDF object nesting.',
        'Mis informes figuran en <b>nueve avisos de seguridad, cuatro con CVE</b>. También corregí el desbordamiento de pila en lopdf al limitar el anidamiento de objetos PDF.'))
    d.section(t('Core technologies and education','Tecnologías y formación'),t('Background','Trayectoria'),d.site('/about/#path-title'))
    d.body(t(
        '<b>Python, C++, Rust, Java, GitHub, OSS-Fuzz</b> · Command-line tools, test automation, fuzzing, parser testing and code review.',
        '<b>Python, C++, Rust, Java, GitHub, OSS-Fuzz</b> · Herramientas de línea de comandos, automatización de pruebas, fuzzing, analizadores y revisión de código.'))
    d.body(t(
        '<b>PhD in Computer Science</b> · Saarland University, expected November 2027.',
        '<b>Doctorado en Informática</b> · Universidad del Sarre, fin previsto en noviembre de 2027.'))
    d.body(degree(d))
    d.end()


def engineering_more(d,data):
    t=d.t
    d.start(t('Systems and security work','Sistemas y seguridad'))
    d.section(t('Maintaining Fandango','Mantenimiento de Fandango'),t('Engineering notes','Artículo técnico'),d.site('/blog/maintaining-fandango/'))
    d.body(t(
        'I wrote the first command-line interface and separated the search into three components for candidate management, scoring and tuning. When continuous runs became possible, I capped input growth to limit memory use on long runs.',
        'Escribí la primera interfaz de línea de comandos y dividí el algoritmo en tres partes para gestionar candidatos, puntuarlos y ajustar parámetros. Cuando añadimos la ejecución continua, fijé un tope al tamaño de las entradas para controlar el consumo de memoria.'))
    d.body(t(
        'I built Fanbase to share versioned test specifications. The command-line client lets a team install the exact rules used in an earlier experiment.',
        'Creé Fanbase para compartir especificaciones con control de versiones. El cliente de línea de comandos permite instalar las reglas exactas de un experimento anterior.'))
    d.section(t('Automated testing','Automatización de pruebas'),t('Benchmarks','Resultados'),d.site('/research/'))
    d.result(t(
        'Generated grammars with DoGFuzz for <b>2,043 of 2,048 APIs</b> from their documentation. A generated test exposed a TensorFlow calculation error.',
        'Con DoGFuzz generamos gramáticas para <b>2043 de las 2048 API</b> a partir de su documentación. Una prueba reveló un error de cálculo en TensorFlow.'))
    d.result(t(
        'Generated complete protocol exchanges with Fandango and covered <b>80.3% of LightFTP statements</b> in about 13.5 minutes.',
        'Con Fandango generamos conversaciones completas y cubrimos el <b>80,3 % de las instrucciones de LightFTP</b> en unos 13,5 minutos.'))
    d.result(t(
        'Compared certificate validation in <b>three libraries</b> with FanCert and uncovered a vulnerability in GnuTLS.',
        'Con FanCert comparamos la validación de certificados en <b>tres bibliotecas</b> y descubrimos una vulnerabilidad en GnuTLS.'))
    d.section(t('Security advisories','Avisos de seguridad'),t('All nine credits','Nueve reconocimientos'),d.site('/impact/?status=advisory#records'))
    for a in data['notices']:
        if not a.get('informational'):
            finding = t(a['title'],a['es']['title'])
            d.row(a['id'],'<b>'+escape(a['product'])+'</b> · '+escape(finding),url=a['url'],left=132,rule=True,size=9.95,label_size=9.4)
    d.section(t('Earlier experience','Experiencia anterior'),t('Timeline','Trayectoria'),d.site('/about/#path-title'))
    d.body(t(
        '<b>Max Planck Institute for Security and Privacy</b> · Visiting researcher, Bochum, September to December 2025. I studied how often generated inputs exercise specific features.',
        '<b>Max Planck Institute for Security and Privacy</b> · Investigador visitante en Bochum de septiembre a diciembre de 2025. Estudié con qué frecuencia las pruebas ejercitan características concretas.'))
    d.result(selection(d))
    d.end()
