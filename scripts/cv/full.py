"""Full CV. Titles, bylines, identifiers and external links use the site's data."""
from xml.sax.saxutils import escape
from layout import SITE, link
from profiles import focus, banner, impact, agent_specs, agent_tests, byline, receiver, xml_testing, latency, integration, reach


def overview(d, data):
    t=d.t
    d.start(banner(d), True)
    d.section(t('Research profile','Perfil investigador'),t('Publications','Publicaciones'),d.site('/research/'))
    d.body(focus(d),size=11.2)
    d.row(t('Test generation','Generación de pruebas'),t(
        'I created Fandango for semantic fuzzing. With Compás, I target one feature. With Tablao, I test combinations of features.',
        'Creé Fandango para hacer fuzzing semántico. Con Compás elijo una característica y con Tablao pruebo combinaciones.'),url=d.site('/#generation'),left=119,label_size=10.05)
    d.row(t('AI for testing','IA y pruebas'),t(
        'I use language models to extract rules from manuals and generate tests from bug reports. DoGFuzz generated grammars for 2,043 Python APIs.',
        'Uso modelos de lenguaje para extraer reglas de manuales y generar pruebas a partir de informes de fallos. DoGFuzz generó gramáticas para 2043 API.'),url=d.site('/#ai'),left=119,label_size=10.05)
    d.row(t('Software security','Seguridad del software'),t(
        'With Tablao we found <b>93 bugs and 14 vulnerabilities</b> in file readers. FanCert uncovered a vulnerability in GnuTLS.',
        'Con Tablao encontramos <b>93 fallos y 14 vulnerabilidades</b> en lectores de archivos. Con FanCert descubrimos una vulnerabilidad en GnuTLS.'),url=d.site('/#security'),left=119,label_size=10.05)
    d.section(t('Research appointments','Experiencia investigadora'),t('Research timeline','Trayectoria'),d.site('/about/#path-title'))
    d.row('CISPA',t(
        'I designed Fandango’s search algorithm and lead development with Andreas Zeller and seven other PhD researchers. We use Fandango to test embedded systems in research collaborations with Bosch and Volkswagen.',
        'Diseñé el algoritmo de búsqueda de Fandango y dirijo su desarrollo con Andreas Zeller y otros siete doctorandos. Usamos Fandango para probar sistemas empotrados en proyectos de investigación con Bosch y Volkswagen.'),
        t('Oct 2023 - Present','Desde oct 2023'), 'https://cispa.de/',
        title=t('Doctoral researcher · Systems security','Investigador predoctoral · Seguridad de sistemas'))
    d.row('Bochum',t(
        'With Marcel Böhme, I studied how input distributions affect coverage. I developed Compás to target specific features in generated tests.',
        'Con Marcel Böhme estudié cómo la distribución de los datos afecta a la cobertura y desarrollé Compás para probar características concretas.'),
        t('Sep - Dec 2025','Sep - dic 2025'),d.site('/research/#compas'),
        title=t('Visiting researcher · Max Planck Institute for Security and Privacy','Investigador visitante · Max Planck Institute for Security and Privacy'))
    d.row(t('Seville','Sevilla'),t(
        'I designed and implemented an iterated greedy algorithm for minimum k-weighted dominating sets with Alfredo García Hernández-Díaz.',
        'Con Alfredo García Hernández-Díaz diseñé e implementé un algoritmo iterativo voraz para hallar conjuntos k-dominantes ponderados de tamaño mínimo.'),
        t('Joined Feb 2023','Inicio en feb 2023'),d.site('/research/#matcom'),
        title=t('Research · Universidad Pablo de Olavide','Investigación · Universidad Pablo de Olavide'))
    d.row(t('Seville','Sevilla'),t(
        'With David Benavides, I studied software product lines and how a user’s choice of features changes the recommendations a system can make.',
        'Con David Benavides estudié líneas de productos software y cómo cambia una recomendación cuando el usuario elige una característica.'),
        t('Joined Jan 2022','Inicio en ene 2022'),d.site('/research/#recommenders'),
        title=t('Research · Diverso Lab, University of Seville','Investigación · Diverso Lab, Universidad de Sevilla'))
    d.section(t('Fellowship and honors','Beca y distinciones'),t('Funding and awards','Financiación y premios'),d.site('/impact/#funding'))
    d.row('Google Research', t(
        'Google PhD Fellowship in Software Engineering and Programming Languages. Google funds my work on specification-based testing with <b>USD 70,000 per year for two years</b>.',
        'Google PhD Fellowship en ingeniería del software y lenguajes de programación. La beca financia mi tesis con <b>70 000 dólares al año durante dos años</b>.'),'2026',data['funding']['url'])
    d.row(t('Seville','Sevilla'), t(
        'My master’s thesis was the only one in my class to earn the highest distinction. My bachelor’s thesis earned it too, ranking in the top 5% in the department.',
        'Matrícula de honor en ambos trabajos de fin de estudios. Mi TFM fue el único de la promoción que la obtuvo y mi TFG estuvo entre el 5 % mejor valorado del departamento.'),'2022, 2023')
    d.section(t('Education','Formación académica'))
    d.row(t('PhD','Doctorado'), t(
        '<b>Computer Science · Saarland University</b><br/>Systems security with Andreas Zeller. Expected November 2027.',
        '<b>Informática · Universidad del Sarre</b><br/>Seguridad de sistemas con Andreas Zeller. Fin previsto en noviembre de 2027.'),
        t('Oct 2023 - Present','Desde oct 2023'))
    d.row(t('MSc','Máster'),t(
        '<b>Software Engineering · University of Seville</b><br/>Machine learning and data engineering. I built XatkitSPL to generate chatbots.',
        '<b>Ingeniería del Software · Universidad de Sevilla</b><br/>Aprendizaje automático e ingeniería de datos. En el TFM desarrollé XatkitSPL para generar asistentes conversacionales.'),
        t('Sep 2022 - Jul 2023','Sep 2022 - jul 2023'),'https://hdl.handle.net/11705/JISBD/2023/9205')
    d.row(t('BSc','Grado'),t(
        '<b>Software Engineering · University of Seville</b><br/>Studied in English. I built WebSPL to generate websites from feature models.',
        '<b>Ingeniería del Software · Universidad de Sevilla</b><br/>Grado en inglés. En el TFG desarrollé WebSPL para generar sitios web.'),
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
            label='arXiv '+p['versionDate'][:4]
            note=p['url'].split('/')[-1]+'v'+str(p['version'])
        if p['kind']=='guide':
            label=t('Reference','Manual')
        title=escape(p['title'])
        d.row(label,byline(p),note,p['url'],title=title,sub=t(en,es) if es else en,
              left=101,size=10.4,lead=1.28,note_size=8.95,weight=1.2)
    d.start(t('Publications','Publicaciones'))
    d.section(t('Research papers','Artículos de investigación'),t('Publication list','Lista de publicaciones'),d.site('/research/'))
    accepted=t('Accepted','Aceptado')
    record('tablao',accepted,
           'With the same limit on valid files, Tablao covered 59.8% more branches on average across eight formats than the better of Fandango and Peach for each format. We found 93 bugs and 14 vulnerabilities in file readers.',
           'Con el mismo límite de archivos válidos, Tablao cubrió de media un 59,8 % más de ramas que el mejor resultado de Fandango y Peach en cada uno de ocho formatos. Encontramos 93 fallos y 14 vulnerabilidades en lectores de archivos.')
    record('fancert',accepted,
           'We uncovered a vulnerability in GnuTLS by comparing how three libraries validate the same certificates.',
           'Al comparar cómo validan tres bibliotecas los mismos certificados, descubrimos una vulnerabilidad en GnuTLS.')
    record('compas',t('Research track','Investigación'),
           'Compás lets testers select features of generated files. Across ten formats, the average share of inputs reaching the targeted code rose from 26% to 100%.',
           'Compás permite elegir las características de los archivos generados. En diez formatos, la proporción media de entradas que alcanzaron el código de interés pasó del 26 % al 100 %.')
    record('fandango',t('Research track','Investigación'),
           'Evolutionary search uses Python checks to guide generation. Across five benchmarks, Fandango generated 29 to 1,355 times as many accepted inputs per second as ISLa.',
           'La búsqueda evolutiva usa comprobaciones en Python. En cinco pruebas, Fandango generó entre 29 y 1355 veces más entradas aceptadas por segundo que ISLa.')
    record('matcom', t('Journal article','Revista'),
           'On 4,000-node graphs, our algorithm found smaller dominating sets in 38.5 seconds on average than Gurobi found in 30 minutes. Mathematics and Computers in Simulation.',
           'En grafos de 4000 nodos, nuestro algoritmo encontró en 38,5 segundos de media conjuntos dominantes más pequeños que los que obtuvo Gurobi en 30 minutos. Mathematics and Computers in Simulation.')
    d.section(t('Tools and short papers','Herramientas y artículos breves'))
    record('testing tools and data showcase',t('Tools and data','Herramientas'))
    record('xavier',t('Tool demo','Demostración'),xml_testing(d))
    record('gnss',t('Workshop','Taller'),receiver(d))
    record('recommenders',t('Short paper','Artículo breve'))
    d.end()

    d.start(t('Tutorials and preprints','Tutoriales y preprints'))
    d.section(t('Tutorials and reference guide','Tutoriales y manual de consulta'),t('Program details','Programas'),d.site('/research/#tutorials'))
    record('icse-tutorial',t('Scheduled','Programado'),
           'In this hands-on tutorial, participants will write and refine specifications with language models and inspect the files that Fandango generates.',
           'Los participantes escribirán y revisarán especificaciones con modelos de lenguaje y comprobarán los archivos que genere Fandango.')
    record('fse-tutorial',t('Tutorial','Tutorial'),
           'Participants wrote executable specifications for file formats and used them to test exchanges between clients and servers.',
           'Enseñamos a describir formatos de archivo y a modelar los intercambios entre clientes y servidores.')
    record('tutorial and reference','2026',
           'A guide to writing grammars and constraints and running tests with Fandango.',
           'Guía para escribir gramáticas y restricciones y ejecutar pruebas con Fandango.')
    d.section(t('Other conference contributions','Otras contribuciones a congresos'))
    record('Hot off the Press','Hot off the Press')
    record('unifuzz',t('Doctoral symposium','Simposio doctoral'))
    d.section('Preprints',t('Manuscripts on arXiv','Manuscritos en arXiv'),d.site('/research/#preprints'))
    record('dogfuzz','',
           'DoGFuzz uses a language model to extract constraints from documentation. It generated grammars for 2,043 of 2,048 APIs. One test revealed a calculation error in TensorFlow.',
           'DoGFuzz usa un modelo de lenguaje para extraer restricciones de la documentación. Generó gramáticas para 2043 de las 2048 API. Una prueba reveló un error de cálculo en TensorFlow.')
    record('fandango-rs','',
           'With Fandango-RS we generated an average of 877 valid programs in a subset of C in just over a minute.',
           'Con Fandango-RS generamos una media de 877 programas válidos en un subconjunto de C en poco más de un minuto.')
    record('protocols','',
           'One grammar drives both sides of a conversation and checks the replies. On LightFTP, our tests covered 80.3% of statements in about 13.5 minutes.',
           'Una gramática describe ambos lados de una conversación y permite comprobar las respuestas. En LightFTP cubrimos el 80,3 % de las instrucciones en unos 13,5 minutos.')
    assert sorted(used)==sorted(p['title'] for p in pub), 'Check the publication list'
    d.end()


def software(d,data):
    t=d.t
    repo,refs,n=data['repos'],data['refs'],data['counts']
    d.start(t('Software and open source','Proyectos y software libre'))
    d.section(t('Testing tools and experiments','Herramientas y experimentos'),t('Project portfolio','Proyectos'),d.site('/projects/'))
    d.row('Fandango',t(
        'I built the search algorithm and command-line interface, review contributions and prepare releases. I split the search into three components and limited input growth during continuous runs.',
        'Implementé el algoritmo de búsqueda y la interfaz de línea de comandos. Reviso cambios y preparo versiones. Separé la búsqueda en tres componentes y limité el crecimiento de las entradas en ejecuciones continuas.'),
        t('Creator and lead','Creador y director'),repo['fandango'])
    d.row(t('Software reach','Distribución'),t(
        f'I founded the Fandango organization, now home to {n["repos"]} public repositories. Across my projects, PyPI and GitHub recorded {n["softwareDownloads"]:,} downloads, including {reach(d,data)} for Fandango. Counts through 29 December 2026 include automated and repeat downloads.',
        f'Fundé la organización Fandango, que reúne {n["repos"]} repositorios públicos. Fandango registró {reach(d,data)}. El total de mis proyectos en PyPI y GitHub fue de {n["softwareDownloads"]:,}. Cifras del 29 de diciembre de 2026, incluidas las repetidas y automáticas.'.replace('249,081','249 081')),
        url=d.site('/impact/#software-reach'))
    d.row('Fanbase',t(
        'I built '+link('Fanbase',repo['fanbase'])+', a versioned registry and command-line client so researchers can share specifications and replay experiments with the same rules. With the same generator, seed and budget, six PNG specifications covered 11% to 27% of libpng’s lines.',
        'Creé '+link('Fanbase',repo['fanbase'])+', un registro y un cliente de línea de comandos para compartir especificaciones y fijar sus versiones. Con el mismo generador, semilla y presupuesto, seis especificaciones de PNG cubrieron entre el 11 % y el 27 % de las líneas de libpng.'),
        t('Registry and CLI','Registro y cliente'),d.site('/blog/same-tool-different-tests/'))
    d.row('Compás',t(
        'Compás rewrites a specification to keep one feature in every file while varying the other compatible features.',
        'Compás modifica la especificación para mantener una característica en todos los archivos y variar las demás que sean compatibles con ella.'),
        'ASE 2026',repo['compas'])
    d.row('Tablao',integration(d).replace('Tablao',link('Tablao',repo['tablao'])),t('Proposed change','Propuesta'),d.site('/blog/maintaining-fandango/'))
    d.row('UniFuzz',t(
        'I presented a prototype for controlling how often particular values appear in generated test data.',
        'Presenté un prototipo para controlar la frecuencia de ciertos valores en los datos de prueba generados.'),'ISSTA 2024',d.site('/research/#unifuzz'))
    d.row('XAVIER',xml_testing(d),'ISSTA 2025',d.site('/research/#xavier'))
    d.section(t('AI for software testing','IA y pruebas de software'),t('Studies','Estudios'),d.site('/#ai'))
    agent_specs(d, left=109)
    agent_tests(d, left=109)
    d.section(t('Reports and patches','Informes y parches'),t('Complete record','Registro completo'),d.site('/impact/#fixes'))
    d.body(impact(d,data)+' '+t(f"{n['pending']} remain under review.",f"Quedan {n['pending']} en revisión."))
    def fix(label,repo):
        return link(label,refs[repo])
    tf,oc,lp,py,kr=[fix(a,b) for a,b in [('TensorFlow','tensorflow/tensorflow'),('OpenCV','opencv/opencv'),('lopdf','J-F-Liu/lopdf'),('pypdf','py-pdf/pypdf'),('Kryo','EsotericSoftware/kryo')]]
    d.row(t('Merged fixes','Parches aceptados'),t(
        f'I fixed a 16-bit integer overflow in {tf}, restored 16-bit BMP decoding in {oc} 4.x and 5.x, and repaired error recovery in {py}. I also bounded nesting in {lp} and allocation during deserialization in {kr}.',
        f'Corregí un desbordamiento de enteros en {tf}, la lectura de BMP de 16 bits en {oc} 4.x y 5.x y la recuperación de archivos en {py}. Limité el anidamiento en {lp} y la reserva de memoria al deserializar datos en {kr}.'))
    d.row(t('Maintainer fix','Tras mi informe'),latency(d),url=refs['inikulin/parse5'])
    d.end()


def security(d,data):
    t=d.t
    d.start(t('Security advisories','Avisos de seguridad'))
    d.section(t('Public security credits','Reconocimientos públicos'),t('Impact directory','Registro de impacto'),d.site('/impact/?status=advisory#records'))
    d.body(t(
        'Nine public advisories credit my reports. Four carry CVE identifiers. For lopdf I also wrote the fix. Each identifier links to the original record.',
        'Nueve avisos de seguridad reconocen mis informes. Cuatro tienen identificador CVE. En lopdf también escribí el parche. Cada identificador enlaza con el aviso original.'),size=11.2)
    groups=[
        ('CVE-', t('CVE records','Registros CVE')),
        (('GO-','RUSTSEC-'),t('RustSec and Go','RustSec y Go')),
        ('GHSA-',t('GitHub security advisories','Avisos de seguridad de GitHub')),
    ]
    used=[]
    for prefixes,label in groups:
        d.section(label,t('Identifier, role and affected software','Identificador, papel y software afectado'))
        for a in data['notices']:
            if not a.get('informational') and a['id'].startswith(prefixes):
                used.append(a['id'])
                title=escape(t(a['title'],a['es']['title']))
                role=t('Reporter and patch author','Informe y parche') if a['product']=='lopdf' else t('Reporter','Informe')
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
        'He dirigido <b>siete trabajos en la Universidad del Sarre</b> sobre validación de certificados, detección de inyecciones, pruebas basadas en propiedades y reparación automática de programas. Uno dio lugar a un artículo en ISSTA 2025. Un estudiante empezó el doctorado en CISPA y otro se incorporó al equipo fundador de una empresa.'),
        t('2024 - Present','Desde 2024'))
    d.row(t('Teaching','Docencia'),t(
        'As a teaching assistant for <b>Security Testing</b> at Saarland University, I helped design exercises, projects and exams for 207 students.',
        'Como ayudante de docencia de <b>Security Testing</b> en la Universidad del Sarre, preparé con el equipo ejercicios, proyectos y exámenes para 207 estudiantes.'),
        '2023 - 2024')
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
    d.section(t('Courses and summer schools','Cursos y escuelas de verano'),'2024',d.site('/about/#training'))
    d.row(t('Summer schools','Escuelas de verano'),t(
        'TAROT Summer School on Software Testing, Verification and Validation, University of Bergamo. Fuzzing and Software Security Summer School, National University of Singapore.',
        'TAROT Summer School on Software Testing, Verification and Validation, Universidad de Bérgamo. Fuzzing and Software Security Summer School, Universidad Nacional de Singapur.'))
    d.row(t('Courses','Cursos'),t(
        'Scientific Writing I and II at CISPA. Cybersecurity Skills at the National Institute of Cybersecurity. Project management with Impulsplus and pitch coaching with Beth Susanne.',
        'Redacción científica I y II en CISPA. Competencias en ciberseguridad en el Instituto Nacional de Ciberseguridad. Gestión de proyectos con Impulsplus y preparación de presentaciones con Beth Susanne.'))
    d.section(t('Technical experience','Experiencia técnica'),t('Code and project history','Código y proyectos'),d.site('/impact/#records'))
    d.row(t('Languages','Lenguajes'),t(
        'Python for Fandango. Open-source patches in C++ (OpenCV), Rust (lopdf), Java (Kryo) and Python (pypdf).',
        'Python en Fandango. Parches en C++ (OpenCV), Rust (lopdf), Java (Kryo) y Python (pypdf).'))
    d.row(t('Test automation','Automatización'),t(
        'Grammar-based generation, semantic fuzzing, protocol testing and regression tests. I added a conformance suite for FlamaPy’s Z3 backend with 15 manually checked models.',
        'Generación con gramáticas, fuzzing semántico, pruebas de protocolos y de regresión. Añadí pruebas de conformidad para el módulo Z3 de FlamaPy con 15 modelos verificados a mano.'))
    d.row(t('Algorithms','Algoritmos'),t(
        'Evolutionary search for test generation and iterated greedy optimization for graph problems. Language models for extracting input constraints from documentation.',
        'Búsqueda evolutiva para generar pruebas y algoritmos voraces iterativos para optimizar problemas de grafos. Modelos de lenguaje para extraer restricciones de la documentación.'))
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
        'I write in English and Spanish about how I build and evaluate testing tools. My articles use small examples that readers can try in their browser.',
        'Escribo en español e inglés sobre cómo desarrollo y evalúo mis herramientas de pruebas. En los artículos uso ejemplos que se pueden probar en el navegador.'))
    d.body('  ·  '.join(link(title,d.site('/blog/'+slug+'/')) for title,slug in [
        (t('Maintaining Fandango','Mantener Fandango'),'maintaining-fandango'),
        (t('Testing one feature','Probar una característica'),'testing-one-feature'),
        (t('Testing protocols','Probar protocolos'),'when-the-input-is-a-conversation'),
    ]))
    d.end()
