const modules = import.meta.glob(['../content/posts/*.md','../content/stories/*.md'], { eager: true });
const spanishModules = import.meta.glob(['../content/posts-es/*.md','../content/stories-es/*.md'], { eager: true });

const parsePosts = (entries) => Object.entries(entries)
  .map(([path, module]) => ({
    isStory: /\/stories(?:-es)?\//.test(path),
    slug: path.split('/').pop().replace(/\.md$/, ''),
    ...module.frontmatter,
    Content: module.Content,
  }))
  .map(post => {
    if (post.isStory && (!post.story || !Number.isInteger(post.order))) throw new Error('Missing project story metadata: ' + post.slug);
    if (post.thesis && (!post.home || !post.project)) throw new Error('Missing homepage copy or artwork: ' + post.slug);
    if (!post.isStory && !post.date) throw new Error('Missing essay date: ' + post.slug);
    return post;
  })
  .sort((a, b) => (b.date || '').localeCompare(a.date || ''));
export const posts = parsePosts(modules);
export const postsEs = parsePosts(spanishModules);

export const storiesFor = locale => (locale === 'es' ? postsEs : posts)
  .filter(post => post.isStory)
  .sort((a, b) => a.order - b.order);

export const getPost = (slug, locale = 'en') =>
  (locale === 'es' ? postsEs : posts).find(post => post.slug === slug);

export const postUrl = (post, locale = 'en') => `${locale === 'es' ? '/es' : ''}/blog/${post.slug}/`;

export const exampleLabel = (key, locale) => ({
  ticket: { en:'Try the two tickets', es:'Compara los dos billetes' },
  png: { en:'Try the PNG simulation', es:'Prueba la simulación con imágenes PNG' },
  lengths: { en:'Change the list length', es:'Cambia la longitud de la lista' },
})[key]?.[locale];
