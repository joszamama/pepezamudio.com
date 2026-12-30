"""Editorial regression tests. Run on PDF text, independent of the formatting code."""
from hashlib import sha256

def fixed_template(root):
    # The PZ mark and typeface come from the website template.
    hashes = {
        'public/favicon.svg':'3fae361c6ceaaf4f9023ec108718f9130148ff01f8a1b226299fb66d139485be',
        'public/fonts/inter-latin.woff2':'7607354f1c7c3affaa83d5efbc70b35528d5f4a9d2976f5537c21a5ffc9caa90',
    }
    for file,h in hashes.items():
        assert sha256((root/file).read_bytes()).hexdigest()==h, file+' differs from the published template'

def words(s):
    return ''.join(ch for ch in s.casefold() if ch.isalnum())

def author(name):
    if name=='Viet-Man Le': return 'V.-M. Le'
    parts=name.split()
    if name=='José Antonio Zamudio Amaya': return 'J. A. Zamudio Amaya'
    if name=='José A. Zamudio': return 'J. A. Zamudio'
    return ' '.join(p[0]+'.' for p in parts[:-1])+' '+parts[-1]

def check_text(lang,pages,data):
    en=lang=='en'
    body=' '.join(pages)
    compact=words(body)
    first=words(pages[0])
    def need(s,where=compact):
        assert words(s) in where, (lang,'missing',s)
    pubs=data['publications']
    papers={p['id']:p for p in pubs if p['track'] in ('research paper','journal article','conference paper')}
    # Author-confirmed roles. Alphabetical sorting alone cannot establish contribution.
    four=('fandango','compas','tablao','matcom')
    assert set(papers)==set(four)|{'fancert'}
    assert papers['matcom']['authors']=='Eva Barrena, Sergio Bermudo, A. G. Hernández-Díaz, A. D. López-Sánchez, José A. Zamudio'
    for k in four[:3]: assert papers[k]['authors'].split(', ')[0]=='José Antonio Zamudio Amaya'
    assert papers['fancert']['authors'].split(', ')[2]=='José Antonio Zamudio Amaya'
    for s in ('Google PhD Fellowship','CISPA','Fandango','Compás','Tablao','2027'): need(s)
    assert body.count('DoGFuzz')==1 and 'DoGFuzz' in pages[2].split('Preprints')[-1] and 'Preprints' in pages[2]
    need('ICSE 2027 Scheduled' if en else 'ICSE 2027 Programado')
    assert words(pages[1]).count('firstauthor' if en else 'primerautor')==4
    for key,p in papers.items():
        first_author='First author' if en else 'Primer autor'
        coauthor='Coauthor' if en else 'Coautor'
        status=(' Accepted' if en else ' Aceptado') if p.get('accepted') else ''
        role=first_author if key in four else coauthor
        venue='MATCOM' if key=='matcom' else p['venue']
        project={'tablao':'Tablao','compas':'Compás','fandango':'Fandango','fancert':'FanCert',
                 'matcom':'Graph algorithms' if en else 'Algoritmos de grafos'}[key]
        need(venue+' '+p['year']+' '+project+' '+p['title']+status,words(pages[1]))
        own='J. A. Zamudio' if key=='matcom' else 'J. A. Zamudio Amaya'
        need(own+' '+role,words(pages[1]).split(words(p['title']))[1][:120])
    for p in pubs:
        if p['kind']=='preprint':
            dates={'dogfuzz':('7 Dec 2026','7 dic 2026'),
                   'protocols':('26 Feb 2026','26 feb 2026'),
                   'fandango-rs':('23 Jul 2026','23 jul 2026')}
            stamp='arXiv '+p['url'].split('/')[-1]+' v'+str(p['version'])+' '+dates[p['id']][0 if en else 1]
            need(stamp,words(pages[2]))

    region=words(' '.join(pages[1:3]))
    without_roles=region.replace(words('First author' if en else 'Primer autor'),'').replace(words('Coauthor' if en else 'Coautor'),'')
    for paper in pubs:
        name=words(paper['title'])
        byline=words(', '.join(author(a) for a in paper['authors'].split(', ')))
        need(paper['title'],region)
        assert region.count(name)==1,(paper['title'],'duplicate')
        note=paper.get('authorship',{}).get(lang,'')
        need(byline,without_roles.split(name,1)[1][:len(byline)+14])
        if note: need(note,without_roles.split(name,1)[1][:len(byline)+65])
    for s in ['MATCOM 2025','Gurobi','ISLa','38.5','1355','93','14','26','100','Accepted' if en else 'Aceptado']: need(s,region)
    assert 'matcom2024' not in compact

    assert pages[0].startswith('José Antonio Zamudio Amaya\n'+('PhD Researcher at CISPA' if en else 'Doctorando en CISPA'))
    assert all(c not in body for c in ('—', '@cispa', '\ufffd', '\x00'))
    contact=['jose.zamudio [at] cispa.de','pepezamudio.com','Google Scholar','ORCID','github.com/joszamama','LinkedIn']
    positions=[pages[0].find(k) for k in contact+['Research Projects and results' if en else 'Investigación Proyectos y resultados']]
    assert min(positions)>=0 and positions==sorted(positions),positions
    for term in ('CISPA','Python','Google PhD Fellowship','OpenCV','TensorFlow','Compás',
                 'first author of Fandango' if en else 'primer autor de Fandango',
                 'Tablao accepted at ICST 2027' if en else 'Tablao aceptado en ICST 2027',
                 'ISSTA 2025','ASE 2026','MATCOM 2025','ICST 2027',
                 'Expected January 2028' if en else 'Fin previsto en enero de 2028'):
        need(term,first)
    # The three areas must precede the impact record, in parallel, with their own evidence.
    impact_heading=words('Impact and recognition' if en else 'Impacto y reconocimientos')
    research,heading,record=first.partition(impact_heading)
    assert heading
    labels=['Software engineering','Security Vulnerability discovery','AI4SE'] if en else ['Ingeniería del software','Seguridad Vulnerabilidades','AI4SE']
    order=[research.index(words(label)) if words(label) in research else -1 for label in labels]
    assert min(order)>=0 and order==sorted(order),labels
    # A single doctoral question ties the research areas together. Each area
    # should identify a distinct technical contribution before the impact record.
    lead=research[:order[0]]
    for term in (('My PhD','software specifications','I designed Fandango','lead its development','generate inputs','check how a program responds')
                 if en else ('En mi tesis','especificaciones','Diseñé Fandango','dirijo su desarrollo','datos de entrada','comprueba la respuesta')):
        need(term,lead)
    for term in ('unpublished','aún sin publicar','I built an agent','desarrollé un agente','Without taking turns','Sin turnos'):
        assert words(term) not in compact
    topics=[
        ('I created Compás','one feature','Tablao','every combination') if en else ('Creé Compás','una característica','Tablao','todas las combinaciones'),
        ('web services','satellite navigation','should reject') if en else ('servicio web','navegación por satélite','debería rechazar'),
        ('language models','API documentation','file format') if en else ('modelos de lenguaje','documentación de una API','nombre de un formato')]
    for i,keys in enumerate(topics):
        for key in keys:
            need(key, research[order[i]:(order+[len(research)])[i+1]])
    for term in ('AI for software testing','IA y pruebas de software'):
        assert words(term) not in compact
    for term in (str(data['downloads']['count']),'PyPI','Bosch','Volkswagen','CVE','TensorFlow','OpenCV','70000'):
        need(term,record.split(words('Research experience' if en else 'Experiencia investigadora'))[0])
    exp=first.split(words('Research experience' if en else 'Experiencia investigadora'))[-1]
    end=exp.partition(words('Education and honors' if en else 'Formación y distinciones'))
    assert end[1] and exp!=first
    for org in ('CISPA','Max Planck Institute for Security and Privacy','Universidad Pablo de Olavide','Diverso Lab'):
        need(org,end[0])
    for key in ('issues','projects','mine'):
        need(str(data['counts'][key]),first)
    for term in (('Feb Oct 2023','Jan 2022 Oct 2023') if en else ('Feb oct 2023','Ene 2022 oct 2023')):
        need(term,end[0])
    need('Oct 2023 Feb 2024',words(pages[5]))
    # Check each result against its own publication, including the scope of
    # the evaluation. A figure elsewhere in the archive cannot satisfy it.
    for key,terms in {
        'tablao': ('each valid combination','93 bugs','14 vulnerabilities') if en else ('combinaciones válidas','93 fallos','14 vulnerabilidades'),
        'fancert': ('X.509','GnuTLS'),
        'compas': ('chosen feature','ten formats','26% to 100%') if en else ('característica elegida','diez formatos','26 % al 100 %'),
        'fandango': ('Python','five benchmarks','accepted inputs per second','ISLa') if en else ('Python','cinco pruebas','entradas aceptadas por segundo','ISLa'),
        'matcom': ('Gurobi','38.5','4000')
    }.items():
        entry=words(pages[1]).split(words(papers[key]['title']),1)[1]
        entry=entry[:min([entry.index(words(q['title'])) for q in pubs if words(q['title']) in entry] or [len(entry)])]
        for term in terms:
            need(term,entry)
    need('I coauthored a study with Marius Smytzek' if en else 'Soy coautor de un estudio con Marius Smytzek',words(pages[3]))
    need('The team’s agent scored' if en else 'El agente del equipo obtuvo',words(pages[3]))
    for k in ('XatkitSPL','WebSPL','TensorFlow','FlamaPy','OpenCV','parse5','Z3','C++','Python','Java','Rust','GitHub','SWT-bench Lite'):
        assert k in body, k
    for k in ('51','27','182','83.7','23.7','39','159','PyPI','OSS-Fuzz'):
        need(k,words(pages[3]))
    for k in ('issues','projects','mine','resolved','reported','pending','softwareDownloads'):
        need(str(data['counts'][k]),words(pages[3]))
    for row in data['notices']:
        assert row['id'] in pages[4],row['id']
    for row in data['talks']:
        title=row.get('titleEs',row['title']) if not en else row['title']
        need(title,words(pages[6]))

    for degree in (('PhD in Computer Science','MSc in Software Engineering','BSc in Software Engineering') if en else
                   ('Doctorado en Informática','Máster en Ingeniería del Software','Grado en Ingeniería del Software')):
        need(degree,first)
