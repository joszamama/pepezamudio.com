// Canonical website records shared with the public pages. No PDF is an input.
import { publications, projects, contributions, advisories, pressGroups, honorsAndFunding, softwareReach } from '../../src/lib/data.js';
import { advisoryCopy } from '../../src/lib/es-data.js';
import { issues, issueProjectCount, projectCount, resolved, mine, reported, pendingCount, advisoryCount, softwareDownloads } from '../../src/lib/impact.js';
import { talkStops } from '../../src/lib/talks.js';

const talks = talkStops.flatMap(stop => stop.talks.map(t => ({...t,city:stop.city,year:t.event.slice(-4)})))
  .sort((a,b) => b.year.localeCompare(a.year));
const refs = Object.fromEntries(contributions.map(c=>[c.repo,c.url]));
const counts = {issues, projects:issueProjectCount, resolved, resolvedProjects:projectCount, mine, reported,
  pending:pendingCount, advisories:advisoryCount, softwareDownloads, repos:softwareReach.fandangoRepositoryCount};
const repos = Object.fromEntries(projects.filter(p=>!p.hidden).map(p=>[p.id,p.url]));
const funding = honorsAndFunding.find(f=>f.name==='Google PhD Fellowship');
const downloads = softwareReach.downloads.find(d=>d.project==='fandango');
const notices = advisories.map(a=>({...a,es:advisoryCopy[a.id]}));
process.stdout.write(JSON.stringify({publications, repos, refs, counts, notices, pressGroups, funding, downloads, talks}));
