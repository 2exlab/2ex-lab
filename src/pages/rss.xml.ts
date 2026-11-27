import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';

const site = 'https://2exlab.github.io/2ex-lab/';
const escapeXml = (value: string) => value
  .replaceAll('&', '&amp;')
  .replaceAll('<', '&lt;')
  .replaceAll('>', '&gt;')
  .replaceAll('"', '&quot;')
  .replaceAll("'", '&apos;');

export const GET: APIRoute = async () => {
  const articles = await getCollection('articles', ({ data }) => data.editorialStatus === 'published');
  const items = articles
    .sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf())
    .map((article) => {
      const url = new URL(`pesquisas/${article.id}/`, site).toString();
      const author = article.data.authors.map(escapeXml).join(', ');
      return `    <item>
      <title>${escapeXml(article.data.title)}</title>
      <link>${url}</link>
      <guid isPermaLink="true">${url}</guid>
      <description>${escapeXml(article.data.description)}</description>
      <pubDate>${article.data.pubDate.toUTCString()}</pubDate>
      ${author ? `<author>${author}</author>` : ''}
    </item>`;
    }).join('\n');

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>2ex-lab — Pesquisas científicas</title>
    <link>${site}</link>
    <description>Descoberta científica, síntese de pesquisas e conhecimento com evidências.</description>
    <language>pt-BR</language>
${items}
  </channel>
</rss>`;

  return new Response(xml, {
    headers: {
      'Content-Type': 'application/rss+xml; charset=utf-8',
      'Cache-Control': 'public, max-age=3600'
    }
  });
};