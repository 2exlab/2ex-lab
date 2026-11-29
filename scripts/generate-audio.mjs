import { readdir, readFile, mkdir, stat } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { PiperNativeTTS } from 'pipertts';

const contentDir = join(process.cwd(), 'src', 'content', 'pesquisas');
const outputDir = join(process.cwd(), 'public', 'audio');
const previewReview = process.env.VERCEL_ENV === 'preview' || process.env.NODE_ENV === 'development';
const modelUrl = 'https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/cadu/medium/pt_BR-cadu-medium.onnx';

function readFrontmatter(source) {
  const match = source.match(/^---\s*\r?\n([\s\S]*?)\r?\n---\s*\r?\n([\s\S]*)$/);
  if (!match) return null;
  const title = (match[1].match(/^title:\s*[\"']?(.*?)[\"']?\s*$/m) || [])[1] || '';
  const status = (match[1].match(/^editorialStatus:\s*[\"']?([^\"'\n]+)[\"']?\s*$/m) || [])[1]?.trim() || '';
  return { title: title.replace(/[\"']$/, ''), status, body: match[2] };
}

function speechText(markdown, title) {
  const text = markdown
    .replace(/^\s*```[\s\S]*?^\s*```\s*$/gm, ' ')
    .replace(/!\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '$1')
    .replace(/<[^>]+>/g, ' ')
    .replace(/^\s{0,3}#{1,6}\s*/gm, '')
    .replace(/^\s{0,3}>\s?/gm, '')
    .replace(/^\s*[-*+]\s+/gm, '')
    .replace(/^\s*\d+[.)]\s+/gm, '')
    .replace(/\*\*|__|\*|_|~~|\x60/g, '')
    .replace(/\s+([,.;:!?])/g, '$1')
    .replace(/[ \t]+/g, ' ')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
  return title + '.\n\n' + text;
}

await mkdir(outputDir, { recursive: true });
const entries = (await readdir(contentDir)).filter((name) => name.endsWith('.md')).sort();
const articles = [];
for (const name of entries) {
  const source = await readFile(join(contentDir, name), 'utf8');
  const metadata = readFrontmatter(source);
  if (!metadata) continue;
  const eligible = metadata.status === 'published' || (previewReview && metadata.status === 'in-review');
  if (eligible) articles.push({ slug: name.replace(/\.md$/, ''), ...metadata });
}

if (articles.length === 0) {
  console.log('Audio generation skipped: no published articles in this environment.');
  process.exit(0);
}

console.log('Preparing ' + articles.length + ' article audio file(s) with Piper Cadu (pt-BR).');
const tts = await PiperNativeTTS.load({ modelUrl, modelsDir: join(process.cwd(), '.cache', 'piper') });
for (const article of articles) {
  const destination = join(outputDir, article.slug + '.mp3');
  const text = speechText(article.body, article.title);
  if (existsSync(destination)) {
    const existing = await stat(destination);
    if (existing.size > 1024) {
      console.log('Keeping existing audio: ' + article.slug + '.mp3');
      continue;
    }
  }
  await tts.synthesize(text, { outputFormat: 'mp3', outputFile: destination, lengthScale: 1.0, sentenceSilence: 0.25, normalizeAudio: true });
  const result = await stat(destination);
  if (result.size < 1024) throw new Error('Audio output is unexpectedly small: ' + destination);
  console.log('Generated ' + article.slug + '.mp3 (' + Math.round(result.size / 1024) + ' KB)');
}
