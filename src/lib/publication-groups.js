import { publications } from './data.js';

const groups = [
  { id: 'papers', en: 'Research papers', es: 'Artículos de investigación', tracks: ['research paper', 'journal article', 'conference paper'] },
  { id: 'tools', en: 'Tools and demos', es: 'Herramientas y demos', tracks: ['tool demonstration', 'testing tools and data showcase'] },
  { id: 'tutorials', en: 'Tutorials and guides', es: 'Tutoriales y guías', tracks: ['tutorial', 'tutorial and reference'] },
  { id: 'short', en: 'Short papers and other tracks', es: 'Artículos breves y otras contribuciones', tracks: ['short research paper', 'workshop short paper', 'doctoral symposium paper', 'Hot off the Press'] },
  { id: 'preprints', en: 'Preprints', es: 'Preprints', tracks: ['preprint'] },
];

export const publicationGroups = groups.map(group => ({
  ...group,
  entries: publications.filter(paper => group.tracks.includes(paper.track))
    .sort((a,b) => group.id === 'preprints'
      ? (b.versionDate || b.year).localeCompare(a.versionDate || a.year)
      : Number(b.track === 'research paper') - Number(a.track === 'research paper')),
}));

for (const paper of publications) {
  if (groups.filter(group => group.tracks.includes(paper.track)).length !== 1) {
    throw new Error('Expected exactly one publication group for ' + paper.title);
  }
}
