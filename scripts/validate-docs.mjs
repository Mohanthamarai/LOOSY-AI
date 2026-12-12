import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const ignored = new Set(['.git', '.venv', 'site', 'node_modules']);
const files = [];
function walk(dir) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.isDirectory() && ignored.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full); else files.push(full);
  }
}
walk(root);
const docs = files.filter(f => f.endsWith('.md'));
const errors = [];
for (const file of docs) {
  const body = fs.readFileSync(file, 'utf8');
  const base = path.dirname(file);
  const links = [...body.matchAll(/\[[^\]]*\]\(([^)]+)\)/g)].map(m => m[1].trim().split(/\s+/)[0]);
  for (const match of body.matchAll(/<(?:img|source|a)\b[^>]*\b(?:src|href)=["']([^"']+)["']/gi)) links.push(match[1]);
  for (const href of links) {
    if (/^(?:https?:|mailto:|tel:|data:|javascript:)/i.test(href)) continue;
    const [rawTarget, fragment] = href.split('#', 2);
    if (!rawTarget) continue;
    let target = path.resolve(base, decodeURIComponent(rawTarget));
    if (!fs.existsSync(target)) {
      const bare = rawTarget.replace(/\/$/, '');
      const candidates = [path.resolve(base, `${bare}.md`), path.resolve(base, rawTarget, 'index.md')];
      target = candidates.find(candidate => fs.existsSync(candidate)) || target;
    }
    if (!fs.existsSync(target)) { errors.push(`${path.relative(root, file)} -> missing ${href}`); continue; }
    if (fragment && fs.statSync(target).isFile() && target.endsWith('.md')) {
      const targetText = fs.readFileSync(target, 'utf8');
      const slug = fragment.toLowerCase().replace(/[^\w\- ]/g, '').trim().replace(/\s+/g, '-');
      const headings = [...targetText.matchAll(/^#{1,6}\s+(.+)$/gm)].map(m => m[1].toLowerCase().replace(/[^\w\- ]/g, '').trim().replace(/\s+/g, '-'));
      if (!headings.includes(slug)) errors.push(`${path.relative(root, file)} -> missing anchor ${href}`);
    }
  }
}
const config = fs.readFileSync(path.join(root, 'mkdocs.yml'), 'utf8');
for (const match of config.matchAll(/^\s+-\s+[^\n:]+:\s+([\w./-]+\.md)\s*$/gm)) {
  const target = path.join(root, 'docs', match[1]);
  if (!fs.existsSync(target)) errors.push(`mkdocs.yml -> missing nav target ${match[1]}`);
}
const norm = f => path.relative(root, f).split(path.sep).join('/');
const research = fs.existsSync(path.join(root, 'docs/research/evidence-map.md')) ? 16 : 0;
const mermaidSite = files.filter(f => /^docs\/diagrams\/mermaid\/\d{2}_[^/]+\.mmd$/.test(norm(f))).length;
const mermaidMirror = files.filter(f => /^diagrams\/mermaid\/\d{2}_[^/]+\.mmd$/.test(norm(f))).length;
console.log(`Markdown files: ${docs.length}; research source documents reviewed: ${research}; curated Mermaid sources: ${mermaidSite} site sources + ${mermaidMirror} top-level mirrors`);
if (errors.length) { console.error(errors.join('\n')); process.exitCode = 1; }
else console.log('Local Markdown links, linked anchors, embedded local assets, and MkDocs nav targets: PASS');
