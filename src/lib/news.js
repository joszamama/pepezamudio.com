import { publications } from './data.js';

const preprintDate = id => publications.find(p => p.id === id).versionDate;

export const newsFor = (es) => [
  {
    date: '2026-12-22',
    before: es ? 'Con' : 'With',
    between: es ? ' encontramos 93 fallos y 14 vulnerabilidades en lectores de archivos. ICST 2027 aceptó este trabajo y el de ' : ' we found 93 bugs and 14 vulnerabilities in file readers. ICST 2027 accepted this work and our paper on ',
    label: 'Tablao',
    href: '/research/#tablao',
    second: { label: 'FanCert', href: '/research/#fancert' },
  },
  {
    date: '2026-11',
    before: es ? 'Recibí una' : 'Google named me a',
    label: es ? 'Google PhD Fellowship' : 'PhD Fellow',
    href: 'https://blog.google/company-news/outreach-and-initiatives/google-org/phd-fellows-2026/',
    after: es ? 'en ingeniería del software y lenguajes de programación' : 'in Software Engineering and Programming Languages',
  },
  {
    date: '2026-10',
    before: es ? 'Presenté' : 'I presented',
    label: 'Compás',
    href: '/slides/#compas',
    after: es ? 'en el congreso ASE de Múnich' : 'at ASE in Munich',
  },
  {
    date: preprintDate('dogfuzz'),
    before: es ? 'En el preprint de' : 'Our preprint on',
    label: 'DoGFuzz',
    href: '/research/#dogfuzz',
    after: es ? 'explicamos cómo generar pruebas a partir de la documentación de una API' : 'shows how to turn API documentation into test inputs',
  },
  {
    date: preprintDate('fandango-rs'),
    before: es ? 'Actualizamos el preprint de' : 'We updated our preprint on',
    label: 'Fandango-RS',
    href: '/research/#fandango-rs',
    after: es ? 'sobre generación de programas para probar compiladores' : 'for generating programs to test compilers',
  },
  {
    date: preprintDate('protocols'),
    before: es ? 'Actualizamos nuestro preprint sobre' : 'We updated our preprint on',
    label: es ? 'pruebas de protocolos de red' : 'network protocol testing',
    href: '/research/#protocols',
  },
  {
    date: '2026-07',
    before: es ? 'Mis coautores y yo impartimos un' : 'My coauthors and I taught a',
    label: es ? 'tutorial de Fandango' : 'Fandango tutorial',
    href: '/research/#fse-tutorial',
    after: es ? 'en el congreso FSE de Montreal' : 'at FSE in Montréal',
  },
].sort((a,b) => b.date.localeCompare(a.date));
