"""Full CV. Titles, bylines, identifiers and external links use the site's data."""
from functools import partial
from xml.sax.saxutils import escape
from layout import SITE, link
from profiles import copy, citation, banner, impact, agent_specs, agent_tests, receiver, xml_testing, latency, integration, reach


def overview(d, data):
    t=d.t
    d.start(banner(d), True)
    n=data['counts']
    d.section(t('Research','Investigación'),t('Projects and results','Proyectos y resultados'),d.site('/#questions'))
    d.body(copy(d,'lead'),size=11.2)
    for k,label,note,path in [
        ('se',t('Software engineering','Ingeniería del software'),t('Test generation','Generación de pruebas'),'/#generation'),
        ('security',t('Security','Seguridad'),t('Vulnerability discovery','Vulnerabilidades'),'/#security'),
        ('ai','AI4SE',t('Language models','Modelos de lenguaje'),'/#ai')]:
        d.row(label,copy(d,k),note,d.site(path),left=123,label_size=10.05)
    record=partial(d.row,left=123)
    d.section(t('Impact and recognition','Impacto y reconocimientos'),t('Open-source record','Contribuciones'),d.site('/impact/'))
    record(t('Software adoption','Uso de Fandango'),t(
        f"We use Fandango in embedded systems research with Bosch and Volkswagen. It has <b>{data['downloads']['count']:,} PyPI downloads</b>.",
        f"Probamos sistemas empotrados con Fandango en proyectos de investigación con Bosch y Volkswagen. Fandango suma <b>{data['downloads']['count']:,} descargas en PyPI</b>.".replace(',',' ')),
        url=d.site('/impact/#software-reach'))
    record(t('Open source','Software libre'),t(
        f"I reported or helped fix <b>{n['issues']} issues across {n['projects']} projects</b>. I wrote {n['mine']} fixes, including patches for TensorFlow and OpenCV. Nine advisories credit my reports, four with CVE IDs.",
        f"Notifiqué o ayudé a corregir <b>{n['issues']} incidencias en {n['projects']} proyectos</b>. Escribí {n['mine']} parches, entre ellos los de TensorFlow y OpenCV. Mis informes figuran en nueve avisos de seguridad, cuatro con CVE."),
        url=d.site('/impact/#fixes'))
    record(t('Publications','Publicaciones'),copy(d,'papers'),url=d.site('/research/'))
    record('Google Research', t(
        'Google PhD Fellowship in Software Engineering and Programming Languages. <b>USD 70,000 per year for two years</b> to study specification-based testing.',
        'Google PhD Fellowship en ingeniería del software y lenguajes de programación. <b>70 000 dólares al año durante dos años</b>.'),'2026',data['funding']['url'])
    d.section(t('Research experience','Experiencia investigadora'),t('Research timeline','Trayectoria'),d.site('/about/#path-title'))
    record('Saarbrücken',t(
        'I develop Fandango with Andreas Zeller and seven other PhD researchers. I review Python code, investigate bug reports and prepare releases.',
        'Desarrollo Fandango en Python con Andreas Zeller y otros siete doctorandos. Reviso código, investigo fallos y preparo versiones.'),
        t('Oct 2023 - present','Desde oct 2023'), 'https://cispa.de/',
        title=t('Doctoral researcher in systems security · CISPA','Investigador predoctoral en seguridad de sistemas · CISPA'))
    record('Bochum',t(
        'I developed Compás in Marcel Böhme’s group, applying feature models from software product lines to test generation.',
        'Desarrollé Compás en el grupo de Marcel Böhme. Apliqué modelos de características de líneas de productos software a la generación de pruebas.'),
        t('Sep - Dec 2025','Sep - dic 2025'),d.site('/research/#compas'),
        title=t('Visiting researcher · Max Planck Institute for Security and Privacy','Investigador visitante · Max Planck Institute for Security and Privacy'))
    record(t('Seville','Sevilla'),t(
        'I designed and implemented an iterated greedy algorithm for graph optimization with Alfredo García Hernández-Díaz (MATCOM 2025).',
        'Diseñé e implementé con Alfredo García Hernández-Díaz un algoritmo de optimización en grafos (MATCOM 2025).'),
        t('Feb - Oct 2023','Feb - oct 2023'),d.site('/research/#matcom'),
        title=t('Student researcher · Universidad Pablo de Olavide','Investigador en formación · Universidad Pablo de Olavide'))
    record(t('Seville','Sevilla'),t(
        'I studied how feature models can guide recommendations (SPLC 2023).',
        'Estudié el uso de modelos de características en recomendaciones (SPLC 2023).'),
        t('Jan 2022 - Oct 2023','Ene 2022 - oct 2023'),d.site('/research/#recommenders'),
        title=t('Student researcher · Diverso Lab, University of Seville','Investigador en formación · Diverso Lab, Universidad de Sevilla'))
    d.section(t('Education and honors','Formación y distinciones'),t('University record','Trayectoria académica'),d.site('/about/#path-title'))
    record('Saarbrücken', t(
        '<b>PhD in Computer Science · Saarland University</b><br/>Systems security with Andreas Zeller. Expected January 2028.',
        '<b>Doctorado en Informática · Universidad del Sarre</b><br/>Seguridad de sistemas con Andreas Zeller. Fin previsto en enero de 2028.'),
        t('Oct 2023 - present','Desde oct 2023'))
    record(t('Seville','Sevilla'),t(
        '<b>MSc in Software Engineering · University of Seville</b><br/>My thesis, XatkitSPL, was the only one in my class to earn highest honors.',
        '<b>Máster en Ingeniería del Software · Universidad de Sevilla</b><br/>Mi TFM, XatkitSPL, fue el único de mi promoción con matrícula de honor.'),
        t('Sep 2022 - Jul 2023','Sep 2022 - jul 2023'),'https://hdl.handle.net/11705/JISBD/2023/9205')
    record(t('Seville','Sevilla'),t(
        '<b>BSc in Software Engineering · University of Seville</b><br/>Thesis on WebSPL with highest honors, top 5% in the department.',
        '<b>Grado en Ingeniería del Software · Universidad de Sevilla</b><br/>TFG con matrícula de honor, entre el 5 % mejor valorado del departamento.'),
        t('Sep 2018 - Jul 2022','Sep 2018 - jul 2022'),'https://hdl.handle.net/11705/JISBD/2022/2185')
    d.end()


def papers(d, data):
    t=d.t
    pub=data['publications']
    def fetch(key):
        return next(p for p in pub if p.get('id')==key or p['track']==key)
    used=[]
    def record(key,note,en='',es=None):
        p=fetch(key)
        used.append(p['title'])
        venue='MATCOM' if key=='matcom' else p['venue']
        label=venue+' '+p['year']
        if p['kind']=='preprint':
            label='arXiv '+p['url'].rsplit('/',1)[1]
            year,month,day=p['versionDate'].split('-')
            months=t('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec','ene feb mar abr may jun jul ago sep oct nov dic').split()
            note=f"v{p['version']} · {int(day)} {months[int(month)-1]} {year}"
        if p['kind']=='guide':
            label=t('Reference','Manual')
        title=escape(p['title'])
        if p.get('accepted'):
            title+='  ·  '+t('Accepted','Aceptado')
        # Keep individual contributions in the byline. Some extractors read
        # the entire column of venue names before reading paper titles.
        role=''
        if key in ('tablao','fancert','compas','fandango','matcom'):
            role=note
            note={'tablao':'Tablao','fancert':'FanCert','compas':'Compás','fandango':'Fandango',
                  'matcom':t('Graph algorithms','Algoritmos de grafos')}[key]
        d.row(label,citation(p,d,role),note,p['url'],title=title,sub=t(en,es) if es else en,
              left=109 if d.number==3 else 101,size=10.4,lead=1.28,note_size=8.95,weight=1.2)
    d.start(t('Publications','Publicaciones'))
    d.section(t('Research papers','Artículos de investigación'),t('Publication list','Lista de publicaciones'),d.site('/research/'))
    first=t('first author','primer autor')
    record('tablao',first,
           'We tested feature combinations in file readers and found 93 bugs and 14 vulnerabilities. At the same valid-file limit, Tablao covered 59.8% more branches on average across eight formats. We compared it with the better of Fandango and Peach on each format.',
           'Al probar combinaciones de características hallamos 93 fallos y 14 vulnerabilidades en lectores de archivos. Con el mismo límite de archivos válidos, Tablao cubrió de media un 59,8 % más de ramas en ocho formatos. En cada uno lo comparamos con el mejor resultado de Fandango y Peach.')
    record('fancert',t('coauthor','coautor'),
           'Comparing X.509 certificate validation across three libraries revealed a vulnerability in GnuTLS.',
           'Las diferencias entre tres bibliotecas al validar certificados X.509 revelaron una vulnerabilidad en GnuTLS.')
    record('compas',first,
           'We targeted 41 feature choices across ten formats. With Compás, the average share of inputs reaching the relevant code rose from 26% to 100%.',
           'Estudiamos 41 opciones en diez formatos. Con Compás, la proporción media de entradas que ejecutaron el código de interés pasó del 26 % al 100 %.'),
    record('fandango',first,
           'Across five benchmarks, Fandango generated 29 to 1,355 times as many accepted inputs per second as ISLa. On TAR archives, ISLa covered more combinations of grammar rules.',
           'En cinco pruebas, la tasa de entradas aceptadas por segundo de Fandango fue entre 29 y 1355 veces la de ISLa. En TAR, ISLa cubrió más combinaciones de reglas.')
    record('matcom',first,
           'With Alfredo García Hernández-Díaz, I designed an iterated greedy algorithm for minimum k-weighted dominating sets. On 4,000-vertex graphs, it averaged 38.5 seconds and found smaller sets than Gurobi found in 30 minutes.',
           'Diseñé con Alfredo García Hernández-Díaz un algoritmo voraz iterativo. En grafos de 4000 vértices tardó 38,5 segundos de media y halló conjuntos dominantes menores que los de Gurobi en 30 minutos.')
    d.section(t('Tools and short papers','Herramientas y artículos breves'))
    record('testing tools and data showcase',t('Tools and data','Herramientas y datos'),
           'We combined grammars, Python constraints and evolutionary search to keep fields consistent.',
           'Combinamos gramáticas, restricciones en Python y búsqueda evolutiva para generar valores coherentes entre campos.')
    record('xavier',t('Tool demo','Demostración'),xml_testing(d))
    record('gnss',t('Workshop','Taller'),receiver(d))
    record('recommenders',t('Short paper','Artículo breve'),
           'Feature models let us update the available options after each user choice.',
           'Actualizamos las opciones tras cada elección del usuario con modelos de características.')
    d.end()

    d.start(t('Tutorials and preprints','Tutoriales y preprints'))
    d.section(t('Tutorials and reference guide','Tutoriales y manual de consulta'),t('Program details','Programas'),d.site('/research/#tutorials'))
    record('icse-tutorial',t('Scheduled','Programado'),
           'In this hands-on tutorial, participants will write and refine specifications with language models and inspect the files that Fandango generates.',
           'Los participantes escribirán y revisarán especificaciones con modelos de lenguaje y comprobarán los archivos que genere Fandango.')
    record('fse-tutorial',t('Tutorial','Tutorial'),
           'I co-taught a hands-on tutorial on writing executable specifications in Python to test files and conversations between programs.',
           'Impartí con mis coautores un tutorial práctico sobre cómo escribir especificaciones ejecutables en Python para probar archivos e intercambios entre programas.')
    record('tutorial and reference',t('Documentation','Documentación'),
           'A guide to writing grammars and constraints and running tests with Fandango.',
           'Guía para escribir gramáticas y restricciones y ejecutar pruebas con Fandango.')
    d.section(t('Other conference contributions','Otras contribuciones a congresos'))
    record('Hot off the Press','Hot off the Press',
           'We showed how a Python check for agreement between fields can guide the search for new inputs that satisfy the same constraint.',
           'Mostramos cómo una función de Python que comprueba si varios campos concuerdan puede guiar la búsqueda de entradas que cumplan esa condición.')
    record('unifuzz',t('Doctoral symposium','Simposio doctoral'),
           'I presented UniFuzz, a prototype that lets developers control how often a given value appears in a test suite.',
           'Presenté UniFuzz, un prototipo para controlar con qué frecuencia aparece un valor en un conjunto de pruebas.')
    d.section('Preprints',t('Manuscripts on arXiv','Manuscritos en arXiv'),d.site('/research/#preprints'))
    record('dogfuzz','',
           'DoGFuzz uses a language model to extract constraints from documentation. It generated grammars for 2,043 of 2,048 APIs across five Python libraries. One test exposed a counting error in TensorFlow.',
           'DoGFuzz usa un modelo de lenguaje para extraer restricciones de la documentación. Generó gramáticas para 2043 de las 2048 API de cinco bibliotecas de Python. Una prueba reveló un error de recuento en TensorFlow.')
    record('fandango-rs','',
           'To test compilers, we used Fandango-RS to generate programs in a subset of C. We averaged 877 valid programs in just over a minute.',
           'Para probar compiladores generamos programas en un subconjunto de C. Con Fandango-RS obtuvimos una media de 877 programas válidos en poco más de un minuto.')
    record('protocols','',
           'We used the same specification to generate client requests and check server replies. On LightFTP, our tests covered 80.3% of statements in about 13.5 minutes.',
           'Usamos la misma especificación para generar las peticiones del cliente y comprobar las respuestas del servidor. En LightFTP cubrimos el 80,3 % de las instrucciones en unos 13,5 minutos.')
    assert sorted(used)==sorted(p['title'] for p in pub), 'Check the publication list'
    d.end()


def software(d,data):
    t=d.t
    repo,refs,n=data['repos'],data['refs'],data['counts']
    d.start(t('Research software and open source','Software de investigación y código abierto'))
    d.section(t('Systems and experiments','Sistemas y experimentos'),t('Projects','Proyectos'),d.site('/projects/'))
    d.row('Fandango',t(
        'I designed this open-source Python fuzzer. Its search algorithm scores candidate inputs against a grammar and Python constraints, then uses those scores to choose what to keep, change or combine. I separated scoring, selection and search settings to bound memory use during long runs.',
        'Diseñé este fuzzer de código abierto en Python. El algoritmo puntúa las entradas según las reglas que cumplen y decide qué conservar, modificar o combinar. Separé la puntuación, la selección y los parámetros de búsqueda para limitar el uso de memoria en ejecuciones largas.'),
        t('Lead developer','Dirección técnica'),repo['fandango'])
    d.row('Compás',t(
        'I built Compás to rule out incompatible choices and rewrite a Fandango specification so every file includes the requested feature. Other features can still vary.',
        'Creé Compás para descartar opciones incompatibles y adaptar la especificación de Fandango. Todos los archivos incluyen la característica elegida y las demás pueden variar.'),
        'ASE 2026',repo['compas'])
    d.row('Tablao',integration(d).replace('Tablao',link('Tablao',repo['tablao']),1),t('Integration tests','Integración'),d.site('/blog/maintaining-fandango/'))
    d.row('Fanbase',t(
        'I built a registry and CLI to share versioned test specifications. In my '+link('libpng experiment',d.site('/blog/same-tool-different-tests/'))+', six specifications gave <b>11% to 27%</b> line coverage with the same generator, seed and test budget.',
        'Creé un registro y un cliente de consola para compartir especificaciones con control de versiones. En mi '+link('experimento con libpng',d.site('/blog/same-tool-different-tests/'))+', seis especificaciones dieron <b>entre un 11 % y un 27 %</b> de cobertura de líneas con el mismo generador, semilla y número de pruebas.'),
        t('Registry and CLI','Registro y cliente'),repo['fanbase'])
    total_es=f'{n["softwareDownloads"]:,}'.replace(',',' ')
    d.row(t('Distribution','Distribución'),t(
        f'I founded the Fandango organization, which hosts {n["repos"]} public repositories. Across my projects, PyPI and GitHub recorded {n["softwareDownloads"]:,} downloads, including {reach(d,data)} for Fandango. Counts include repeat and automated downloads.',
        f'Fundé la organización Fandango, que reúne {n["repos"]} repositorios públicos. Mis proyectos suman {total_es} descargas en PyPI y GitHub. Fandango registró {reach(d,data)}. Las cifras incluyen descargas automáticas y repetidas.'),
        t('29 Dec 2026','29 dic 2026'),d.site('/impact/#software-reach'))
    d.row('UniFuzz',t(
        'I presented a prototype to control how often specific values occur in generated test data.',
        'Presenté un prototipo para controlar la frecuencia de ciertos valores en los datos de prueba generados.'),'ISSTA 2024',d.site('/research/#unifuzz'))
    d.row('XAVIER',xml_testing(d),'ISSTA 2025',d.site('/research/#xavier'))
    agent_specs(d,left=109)
    agent_tests(d,left=109)
    d.row(t('Product lines','Líneas de productos'),t(
        'I built '+link('WebSPL','https://hdl.handle.net/11705/JISBD/2022/2185')+' to generate WordPress sites and '+link('XatkitSPL','https://hdl.handle.net/11705/JISBD/2023/9205')+' to generate chatbots from the features a user selects.',
        'Creé '+link('WebSPL','https://hdl.handle.net/11705/JISBD/2022/2185')+' para generar sitios de WordPress y '+link('XatkitSPL','https://hdl.handle.net/11705/JISBD/2023/9205')+' para crear chatbots a partir de las características que elige el usuario.'))
    d.section(t('Open-source contributions','Contribuciones al software libre'),t('All records','Registro completo'),d.site('/impact/#fixes'))
    d.body(impact(d,data))
    d.row('TensorFlow',t(
        'I fixed a 16-bit integer overflow in GatherNd. The merged patch rejects index counts outside the range of the kernel’s integer type.',
        'Corregí un desbordamiento de enteros de 16 bits en GatherNd. El parche rechaza recuentos de índices que el tipo de datos no puede representar.'),
        t('Merged patch','Parche integrado'),refs['tensorflow/tensorflow'])
    d.row('OpenCV',t(
        'I fixed the C++ decoder for 16-bit BI_BITFIELDS images with V4 or V5 headers. Both branches now read these BMPs instead of returning an empty image.',
        'Corregí en C++ la lectura de BMP de 16 bits con BI_BITFIELDS y cabeceras V4 o V5. Ambas ramas ya leen estas imágenes sin devolver un resultado vacío.'),
        '4.x · 5.x',d.site('/impact/?status=mine&project=OpenCV#records'))
    d.row('parse5',latency(d),t('Maintainer fix','Tras mi aviso'),refs['inikulin/parse5'])
    d.row(t('Parser fixes','Otros parches'),t(
        'I limited PDF nesting in '+link('lopdf',refs['J-F-Liu/lopdf'])+' to fix a stack overflow, validated allocation sizes in '+link('Kryo',refs['EsotericSoftware/kryo'])+' and repaired cross-reference recovery in '+link('pypdf',refs['py-pdf/pypdf'])+'.',
        'Limité el anidamiento en '+link('lopdf',refs['J-F-Liu/lopdf'])+' para evitar un desbordamiento de pila, validé tamaños antes de reservar memoria en '+link('Kryo',refs['EsotericSoftware/kryo'])+' y corregí la recuperación de referencias cruzadas en '+link('pypdf',refs['py-pdf/pypdf'])+'.'))
    d.end()


def security(d,data):
    t=d.t
    d.start(t('Security advisories','Avisos de seguridad'))
    d.section(t('Public security credits','Reconocimientos públicos'),t('Impact directory','Registro de impacto'),d.site('/impact/?status=advisory#records'))
    d.body(t(
        'I reported vulnerabilities in open-source parsers and libraries. <b>Nine security advisories</b> credit my reports, including <b>four CVEs</b>. I also wrote the fix for lopdf in Rust.',
        'Comuniqué vulnerabilidades en bibliotecas y analizadores de código abierto. Mis informes figuran en <b>nueve avisos de seguridad</b>, cuatro con <b>identificador CVE</b>. En lopdf también escribí el parche en Rust.'),size=11.2)
    groups=[
        ('CVE-', t('CVE records','Registros CVE')),
        (('GO-','RUSTSEC-'),t('RustSec and Go','RustSec y Go')),
        ('GHSA-',t('GitHub security advisories','Avisos de seguridad de GitHub')),
    ]
    used=[]
    for prefixes,label in groups:
        d.section(label)
        for a in data['notices']:
            if not a.get('informational') and a['id'].startswith(prefixes):
                used.append(a['id'])
                title=escape(t(a['title'],a['es']['title']))
                role=t('Reporter and patch author','Autor del informe y del parche') if a['product']=='lopdf' else t('Reporter','Autor del informe')
                d.row(a['id'],title,role,a['url'],title=escape(a['product']),left=146,size=10.6,
                      label_size=10,rule=True)
    assert len(used)==len(set(used))==data['counts']['advisories']
    d.section(t('Informational notices','Notas informativas'),t('Excluded from the nine credits','Fuera de los nueve avisos'))
    for a in data['notices']:
        if a.get('informational'):
            d.row(a['id'],t('I submitted a notice that the package was unmaintained.',
                             'Envié un aviso de que el paquete ya no recibía mantenimiento.'),
                  url=a['url'],title=escape(a['product']),left=146,label_size=10,rule=True)
    d.end()


def teaching(d,data):
    t=d.t
    d.start(t('Teaching, service and skills','Docencia, comités y competencias'))
    d.section(t('Teaching and supervision','Docencia y dirección de trabajos'),t('Teaching record','Docencia'),d.site('/about/#teaching'))
    d.row(t('Supervision','Dirección'),t(
        'I supervised <b>seven theses at Saarland University</b> on certificate validation, injection testing, property-based testing and automated program repair. One led to a paper at ISSTA 2025. One student started a PhD at CISPA and another became a founding engineer at a startup.',
        'He dirigido <b>siete trabajos en la Universidad del Sarre</b> sobre validación de certificados, pruebas de inyección, pruebas basadas en propiedades y reparación automática de programas. Uno dio lugar a un artículo en ISSTA 2025. Un estudiante empezó el doctorado en CISPA y otro se incorporó como ingeniero al equipo fundador de una empresa.'),
        t('2024 - present','Desde 2024'))
    d.row(t('Teaching assistant','Ayudante docente'),t(
        'I helped teach <b>Security Testing</b> at Saarland University and designed exercises, projects and exams with the team for 207 students.',
        'Colaboré en la docencia de <b>Security Testing</b> en la Universidad del Sarre y preparé con el equipo ejercicios, proyectos y exámenes para 207 estudiantes.'),
        t('Oct 2023 - Feb 2024','Oct 2023 - feb 2024'))
    d.row(t('Tutorials','Tutoriales'),t(
        'I co-taught the FSE 2026 tutorial on file formats and network protocols. Our tutorial on writing and refining specifications with language models is scheduled for ICSE 2027.',
        'Impartí con mis coautores el tutorial de FSE 2026 sobre formatos de archivo y protocolos de red. En ICSE 2027 está previsto nuestro tutorial sobre cómo escribir y revisar especificaciones con modelos de lenguaje.'),
        'FSE · ICSE',d.site('/research/#tutorials'))
    d.section(t('Academic service','Revisión científica y comités'),t('All appointments','Todos los cargos'),d.site('/about/#service'))
    d.row('2027',t(
        '<b>ICST</b> · Posters program committee<br/><b>Mutation</b> · Program committee, International Workshop on Mutation Analysis',
        '<b>ICST</b> · Comité de programa de pósteres<br/><b>Mutation</b> · Comité de programa del International Workshop on Mutation Analysis'))
    d.row('2026',t(
        '<b>IEEE TSE and ACM TOSEM</b> · Journal reviewer<br/><b>ASE</b> · Tools and Datasets program committee and Artifact Evaluation Committee<br/><b>ISSTA</b> · Artifact Evaluation Committee',
        '<b>IEEE TSE y ACM TOSEM</b> · Revisor de ambas revistas<br/><b>ASE</b> · Comité de programa de herramientas y datos y comité de evaluación de artefactos<br/><b>ISSTA</b> · Comité de evaluación de artefactos'))
    d.row('2025',t('<b>SBFT 2026</b> · Website chair, Workshop on Search-Based and Fuzz Testing',
                   '<b>SBFT 2026</b> · Responsable de la web del Workshop on Search-Based and Fuzz Testing'))
    d.row('2024',t('<b>Journal of Systems and Software</b> · Reviewer','<b>Journal of Systems and Software</b> · Revisor'))
    d.section(t('Specialization and training','Especialización y formación'),t('Courses','Cursos'),d.site('/about/#training'))
    d.row(t('Summer schools','Escuelas de verano'),t(
        'TAROT Summer School on Software Testing, Verification and Validation, University of Bergamo. Fuzzing and Software Security Summer School, National University of Singapore.',
        'TAROT Summer School on Software Testing, Verification and Validation, Universidad de Bérgamo. Fuzzing and Software Security Summer School, Universidad Nacional de Singapur.'),'2024')
    d.row(t('Courses','Cursos'),t(
        'Scientific Writing I and II at CISPA. Cybersecurity Skills at the National Institute of Cybersecurity. Project management with Impulsplus and pitch coaching with Beth Susanne.',
        'Redacción científica I y II en CISPA. Competencias en ciberseguridad en el Instituto Nacional de Ciberseguridad. Gestión de proyectos con Impulsplus y preparación de presentaciones con Beth Susanne.'),'2024')
    d.row(t('University training','Formación previa'),t(
        'I earned one of 20 places on the machine learning and data engineering track at the University of Seville. I completed my undergraduate degree there in English.',
        'Obtuve una de las 20 plazas de la especialidad de aprendizaje automático e ingeniería de datos de la Universidad de Sevilla, donde cursé el grado íntegramente en inglés.'),
        '2018 - 2023',d.site('/about/#path-title'))
    d.section(t('Technical skills','Competencias técnicas'),t('Code and project history','Código y proyectos'),d.site('/impact/#records'))
    d.row(t('Programming','Programación'),t(
        '<b>Python</b> for Fandango and pypdf. Merged contributions in <b>C++</b> (OpenCV), <b>Rust</b> (lopdf) and <b>Java</b> (Kryo). Code review and release management on GitHub.',
        '<b>Python</b> en Fandango y pypdf. Parches integrados en <b>C++</b> (OpenCV), <b>Rust</b> (lopdf) y <b>Java</b> (Kryo). Revisión de código y gestión de versiones en GitHub.'))
    d.row(t('Test automation','Automatización'),t(
        'Semantic fuzzing, grammar-based test generation, protocol testing and regression testing. I built a conformance suite for '+link('FlamaPy',d.site('/impact/?status=mine&project=FlamaPy#records'))+'’s Z3 backend with <b>15 hand-verified models</b>.',
        'Fuzzing semántico, generación de pruebas con gramáticas, pruebas de protocolos y de regresión. Creé una batería de pruebas de conformidad para el backend Z3 de '+link('FlamaPy',d.site('/impact/?status=mine&project=FlamaPy#records'))+' con <b>15 modelos verificados a mano</b>.'))
    d.row(t('Algorithms and AI','Algoritmos e IA'),t(
        'Evolutionary search, graph optimization, machine learning and data engineering. AI for software engineering (AI4SE) with large language models for constraint extraction and regression test generation.',
        'Búsqueda evolutiva, optimización de grafos, aprendizaje automático e ingeniería de datos. IA aplicada a la ingeniería del software (AI4SE) con modelos de lenguaje para extraer restricciones y generar pruebas de regresión.'))
    d.end()


def outreach(d,data):
    t=d.t
    d.start(t('Talks and outreach','Charlas y divulgación'))
    d.section(t('Talks, demos and workshops','Charlas, demos y talleres'),t('Talks and slides','Presentaciones'),d.site('/slides/'))
    cities={'Vienna':'Viena','Seville':'Sevilla','Munich':'Múnich','Bern':'Berna','Montréal':'Montreal'}
    for event in data['talks']:
        title=event['title']
        if d.lang=='es':
            title=event.get('titleEs',title)
        city=event['city']
        event_name=event['event'][:-5]
        city=t(city,cities.get(city,city))
        url=SITE+event['slides'] if event.get('slides') else event.get('url')
        d.row(event_name,escape(title),event['year']+' · '+city,url,left=151,
              size=10.55,note_size=8.9,weight=1)
    d.section(t('Interviews and coverage','Entrevistas y prensa'),t('Media archive','Archivo de prensa'),d.site('/impact/#media'))
    for g in data['pressGroups']:
        outlets=' · '.join(link(a['outlet'].replace(' ', ' '),a['url']) for a in g['items'])
        d.row(g['date'],outlets,title= 'Google PhD Fellowship' if g['date']=='2026'
              else t('The open-source release of Fandango','El lanzamiento de Fandango como software libre'), left=83, size=10.25)
    d.section(t('Writing for developers','Divulgación técnica'),t('Blog','Blog'),d.site('/blog/'))
    d.body(t(
        'I write in English and Spanish about building and maintaining testing tools. Readers can repeat my experiments and see how a change to a specification affects the tests.',
        'Escribo en español e inglés sobre cómo desarrollo y mantengo herramientas de pruebas. Los lectores pueden repetir mis experimentos y ver cómo cambian las pruebas al modificar una especificación.'))
    d.body('  ·  '.join(link(title,d.site('/blog/'+slug+'/')) for title,slug in [
        (t('Maintaining Fandango','Mantener Fandango'),'maintaining-fandango'),
        (t('Testing one feature','Probar una característica'),'testing-one-feature'),
        (t('Testing protocols','Probar protocolos'),'when-the-input-is-a-conversation'),
    ]))
    d.end()
