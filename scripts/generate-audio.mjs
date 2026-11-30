import { readdir, readFile, mkdir, rm, stat, chmod } from 'node:fs/promises';
import { join } from 'node:path';
import { PiperNativeTTS } from 'pipertts';

const contentDir = join(process.cwd(), 'src', 'content', 'pesquisas');
const outputDir = join(process.cwd(), 'public', 'audio');
const previewReview = process.env.VERCEL_ENV === 'preview' || process.env.NODE_ENV === 'development';
const modelUrl = 'https://huggingface.co/rhasspy/piper-voices/resolve/main/pt/pt_BR/faber/medium/pt_BR-faber-medium.onnx';
const espeakBinary = join(process.cwd(), 'scripts', 'espeak-ng-wasm');
await chmod(espeakBinary, 0o755);

function readFrontmatter(source) {
  const match = source.match(/^---\\s*\\r?\\n([\\s\\S]*?)\\r?\\n---\\s*\\r?\\n([\\s\\S]*)$/);
  if (!match) return null;
  const title = (match[1].match(/^title:\\s*[\\\"']?(.*?)[\\\"']?\\s*$/m) || [])[1] || '';
  const status = (match[1].match(/^editorialStatus:\\s*[\\\"']?([^\\\"'\\n]+)[\\\"']?\\s*$/m) || [])[1]?.trim() || '';
  return { title: title.replace(/[\\\"']$/, ''), status, body: match[2] };
}

function speechText(markdown, title, sample = false) {
  const text = markdown
    .replace(/^\\s*```[\\s\\S]*?^\\s*```\\s*$/gm, ' ')
    .replace(/!\\[([^\\]]*)\\]\\([^)]+\\)/g, '$1')
    .replace(/\\[([^\\]]+)\\]\\([^)]+\\)/g, '$1')
    .replace(/<[^>]+>/g, ' ')
    .replace(/^\\s{0,3}#{1,6}\\s*/gm, '')
    .replace(/^\\s{0,3}>\\s?/gm, '')
    .replace(/^\\s*[-*+]\\s+/gm, '')
    .replace(/^\\s*\\d+[.)]\\s+/gm, '')
    .replace(/\\*\\*|__|\\*|~~|`/g, '')
    .replace(/\\s+([,.;:!?])/g, '$1')
    .replace(/[ \\t]+/g, ' ')
    .replace(/\\n{3,}/g, '\\n\\n')
    .trim();
  const fullText = title + '.\\n\\n' + text;
  if (!sample) return fullText;
  const excerpt = fullText.slice(0, 1800);
  const lastSentence = Math.max(excerpt.lastIndexOf('. '), excerpt.lastIndexOf('? '), excerpt.lastIndexOf('! '));
  if (lastSentence > 900) return excerpt.slice(0, lastSentence + 1);
  const lastSpace = excerpt.lastIndexOf(' ');
  return excerpt.slice(0, lastSpace > 0 ? lastSpace : excerpt.length).replace(/[,:;]$/, '') + '.';
}

await rm(outputDir, { recursive: true, force: true });
await mkdir(outputDir, { recursive: true });
const entries = (await readdir(contentDir)).filter((name) => name.endsWith('.md')).sort();
const articles = [];
for (const name of entries) {
  const source = await readFile(join(contentDir, name), 'utf8');
  const metadata = readFrontmatter(source);
  if (!metadata) continue;
  const eligible = metadata.status === 'published' || (previewReview && metadata.status === 'in-review');
  if (eligible) articles.push({ slug: name.replace(/\\.md$/, ''), ...metadata });
}

const audioArticles = previewReview
  ? articles.filter((article) => article.slug === 'dupla-excepcionalidade-identificacao-e-mascaramento')
  : articles;

if (audioArticles.length === 0) {
  console.log('Audio generation skipped: no eligible articles in this environment.');
  process.exit(0);
}

console.log('Preparing ' + audioArticles.length + ' article audio file(s) with Piper Faber (female, pt-BR).');
const tts = await PiperNativeTTS.load({ modelUrl, modelsDir: join(process.cwd(), '.cache', 'piper'), espeakBinary });
for (const article of audioArticles) {
  const destination = join(outputDir, article.slug + '.mp3');
  const text = speechText(article.body, article.title, previewReview);
  await tts.synthesize(text, {
    outputFormat: 'mp3',
    outputFile: destination,
    lengthScale: 1.0,
    sentenceSilence: 0.35,
    normalizeAudio: true,
    volume: 1.0
  });
  const result = await stat(destination);
  if (result.size < 1024) throw new Error('Audio output is unexpectedly small: ' + destination);
  console.log('Generated ' + article.slug + '.mp3 (' + Math.round(result.size / 1024) + ' KB)');
}
