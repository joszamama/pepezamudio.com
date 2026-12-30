"""Shared citation and result formatting for the bilingual CV."""
import json
from pathlib import Path
from layout import link, NAME
from xml.sax.saxutils import escape


def banner(d):
    return d.t('PhD Researcher at CISPA   /   Google PhD Fellow 2026   /   Saarbrücken, Germany',
               'Investigador predoctoral en CISPA   /   Google PhD Fellow 2026   /   Saarbrücken')


def receiver(d):
    return d.t(
        'We sent <b>100 messages</b> generated with Fandango to a satellite navigation receiver. It accepted every valid message and rejected every invalid one in that run.',
        'Enviamos <b>100 mensajes</b> generados con Fandango a un receptor de navegación por satélite. En esa prueba aceptó todos los mensajes válidos y rechazó todos los inválidos.')


def xml_testing(d):
    return d.t(
        'We generated tests for XML injection from web service specifications, checking whether services distinguish user data from message structure.',
        'A partir de las especificaciones de servicios web generamos pruebas de inyección XML para comprobar si distinguían los datos del usuario de la estructura del mensaje.')


def impact(d,data):
    n=data['counts']
    return d.t(
        f"I submitted reports and patches for <b>{n['issues']} issues across {n['projects']} open-source projects</b>. Of the {n['resolved']} issues resolved in {n['resolvedProjects']} projects, I fixed {n['mine']} and maintainers fixed {n['reported']} after my reports. The other {n['pending']} remain under review.",
        f"Envié informes y parches sobre <b>{n['issues']} incidencias en {n['projects']} proyectos de software libre</b>. De las {n['resolved']} resueltas en {n['resolvedProjects']} proyectos, corregí {n['mine']} y los equipos corrigieron {n['reported']} tras mis avisos. Quedan {n['pending']} en revisión.")


def agent_specs(d, left=111):
    t=d.t
    d.row(t('Format rules','Reglas de formato'),t(
        'We asked large language models (LLMs) to generate reusable input specifications given only a format’s name. Across <b>182 formats</b>, all methods combined found <b>51 bugs in 27 OSS-Fuzz projects</b>.',
        'Pedimos a grandes modelos de lenguaje (LLM) que generaran especificaciones con solo el nombre del formato. En <b>182 formatos</b>, los métodos evaluados revelaron en conjunto <b>51 fallos en 27 proyectos de OSS-Fuzz</b>.'),
        url=d.site('/#ai'),left=left)


def agent_tests(d, left=111):
    t=d.t
    d.row(t('Test agent','Agente de pruebas'),t(
        'Marius Smytzek and I built an agent that generates tests from bug reports and ranks them by how likely they are to reproduce the bug. It scored <b>83.7%</b> on SWT-bench Lite.',
        'Marius Smytzek y yo creamos un agente que genera pruebas a partir de informes de fallos y las ordena según la probabilidad de reproducir el fallo. Obtuvo un <b>83,7 %</b> en SWT-bench Lite.'),
        url=d.site('/#ai'),left=left)


def byline(p,role):
    suffix=(" ("+escape(role).replace(" "," ")+")") if role else ""
    def short(name):
        if name == NAME:
            return '<b>J. A. Zamudio Amaya</b>'+suffix
        if name == 'José A. Zamudio':
            return '<b>J. A. Zamudio</b>'+suffix
        parts=name.split()
        return ' '.join('-'.join(seg[0]+'.' for seg in n.split('-')) for n in parts[:-1])+' '+escape(parts[-1])
    return ', '.join(short(name) for name in p['authors'].split(', '))


def reach(d, data):
    n=data['downloads']['count']
    return link(d.t(f'{n:,} PyPI downloads',f'{n:,} descargas en PyPI'.replace(',',' ')),d.site('/impact/#software-reach'))


def integration(d):
    return d.t(
        'I proposed making Tablao an option in Fandango without changing the default algorithm. In my tests, Tablao generated valid files with <b>all 159 Fanbase specifications</b>.',
        'Probé mi propuesta de integrar Tablao en Fandango como opción. Generó entradas válidas con <b>las 159 especificaciones de Fanbase</b> y conservó el algoritmo anterior por defecto.')


def latency(d):
    return d.t(
        'I reported a quadratic slowdown in HTML parsing. The maintainers’ fix in 8.1.1 cut parsing time for the same 391 KB file <b>from 23.7 seconds to 39 milliseconds</b>.',
        'Detecté y comuniqué un problema de coste cuadrático al analizar HTML. Tras la corrección del equipo en la versión 8.1.1, el tiempo de análisis del mismo archivo de 391 kB pasó <b>de 23,7 segundos a 39 milisegundos</b>.')



COPY = json.loads(Path(__file__).with_name('copy.json').read_text())
def copy(d,key):
    return d.t(*COPY[key])

def citation(p,d,role=''):
    note=p.get('authorship',{}).get(d.lang)
    return byline(p,role)+('<br/>'+escape(note) if note else '')
