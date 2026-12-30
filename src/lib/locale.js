export const localizedHref = (path, locale) => {
  if (locale !== 'es' || !path.startsWith('/')) return path;
  return `/es${path}`;
};

export const englishPath = (path) => path.replace(/^\/es(?=\/|$)/, '') || '/';
export const spanishPath = (path) => `/es${englishPath(path)}`;

// A single project opens its evidence immediately in the contribution archive.
export const recordUrl = (locale, status, project) => {
  const params = new URLSearchParams({ status });
  if (project) params.set('project', project);
  return localizedHref('/impact/', locale) + '?' + params + '#records';
};
