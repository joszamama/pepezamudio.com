import { readdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';

const basePath = process.env.PAGES_BASE_PATH;
if (!basePath || !/^\/[a-zA-Z0-9._/-]*$/.test(basePath) || (basePath !== '/' && basePath.endsWith('/'))) {
  throw new Error('Set PAGES_BASE_PATH to a path such as /pepezamudio.com, or / for a custom domain.');
}

if (basePath === '/') {
  process.exit(0);
}

const outputDirectory = new URL('../dist/', import.meta.url);
let updated = 0;

async function rewriteAssets(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const file = new URL(entry.name + (entry.isDirectory() ? '/' : ''), directory);
    if (entry.isDirectory()) {
      await rewriteAssets(file);
    } else if (['.html', '.css'].includes(path.extname(entry.name))) {
      const source = await readFile(file, 'utf8');
      // Both inline styles and extracted stylesheets can reference local fonts.
      let rewritten = source.replace(/(url\(["']?)\/(?!\/)/g, `$1${basePath}/`);
      if (path.extname(entry.name) === '.html') {
        rewritten = rewritten.replace(/(\b(?:href|src|action|poster|srcset)=["'])\/(?!\/)/g, `$1${basePath}/`);
      }
      if (rewritten !== source) {
        await writeFile(file, rewritten);
        updated += 1;
      }
    }
  }
}

await rewriteAssets(outputDirectory);
console.log(`Prepared ${updated} files for GitHub Pages at ${basePath}/`);
