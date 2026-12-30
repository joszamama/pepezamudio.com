import { filedReports, contributions, advisories, impactProjects, externalRepositoryReach, publications, softwareReach, collaborations } from './data.js';

// Each record is one resolved issue, even for a fix merged on several branches.
// Use the directory's project grouping so multiple repos do not inflate reach.
export const projectKey = repo => Object.keys(impactProjects).find(k => impactProjects[k].repos.includes(repo));
const projects = new Set(contributions.map(item => projectKey(item.repo)));
if (projects.has(undefined)) throw Error('Missing project for resolved issue');
export const resolved = contributions.length;
export const projectCount = projects.size;
export const reported = contributions.filter(c=>c.maintainerFix).length;
export const mine = resolved - reported;

// Open items include proposed patches on existing issues. Count an issue
// only once, whether it has a report, a pull request or both. Advisories
// and standalone regression tests can overlap, so they add nothing here.
const issueId = item => item.issueUrl || item.prUrl || item.url;
const fixes = new Set(contributions.map(issueId));
const pending = filedReports.items.filter(item => !fixes.has(issueId(item)));
const records = [...contributions, ...pending];
const ids = new Set(records.map(issueId));
if (ids.has(undefined) || ids.size !== records.length) throw Error('Missing or duplicate public issue reference');
export const issues = ids.size;
export const pendingCount = pending.length;
export const issueProjectCount = new Set([...projects, ...pending.map(item=>item.project)]).size;
export const advisoryCount = advisories.filter(item=>!item.informational).length;

// One issue may have separate patches for different release branches.
export const branchLinks = issue => [issue, ...issue.otherBranches].map(({branch, url}) => ({
  label:'PR #'+url.split('/').pop()+' ('+branch+')', url,
}));

// Use one dated measure across ecosystems. Report counts never affect the order.
// A project with several repos uses their combined stars. Unmeasured projects follow zero.
export function projectStars(project) {
  const values = project.repos.map(repo=>externalRepositoryReach.stars[repo]).filter(Number.isFinite);
  return values.length ? values.reduce((sum,n)=>sum+n,0) : null;
}
export function byProjectReach(a,b) {
  return (b.stars ?? -1) - (a.stars ?? -1) || a.name.localeCompare(b.name,'en');
}

// Use the publication bylines, excluding both forms of José's name and the guide.
const ownNames = new Set(['José Antonio Zamudio Amaya','José A. Zamudio']);
export const coauthors = new Set(publications.filter(p=>p.kind!=='guide')
  .flatMap(p=>p.authors.split(', ')).filter(author=>!ownNames.has(author)));

// This directory also covers research partnerships outside the listed bylines.
export const institutionCount = new Set(collaborations.flatMap(row => row.institutions)).size;
export const countryCount = new Set(collaborations.map(row => row.place.split(', ').at(-1))).size;

// The first-party snapshot spans personal and organization releases. Never mix in dependencies.
export const softwareDownloads = softwareReach.downloads.reduce((sum,entry)=>sum+entry.count,0);
