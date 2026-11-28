import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { researchCategories } from '../data/categories';

const origin = 'https://2exlab.github.io';
const escapeXml = (value: string) => value
  .replaceAll('&', '&amp;')
  .replaceAll('<', '&lt;')
  .replaceAll('>', '&gt;')
  .replaceAll('"', '&quot;')
  .replaceAll("'", '&apos;');

export const GET: APIRoute = async () => {
  const articles = await getCollection('articles', ({ data }) => data.editorialStatus === 'published');
  const categoryCounts = new Map<string, number>();
  const tagCounts = new Map<string, number>();
  const categoryDates = new Map<string, Date>();
  const tagDates = new Map<string, Date>();

  for (const article of articles) {
    const category = article.data.category;
    categoryCounts.set(category, (categoryCounts.get(category) ?? 0) + 1);
    const articleDate = article.data.updatedDate ?? article.data.pubDate;
    if (!categoryDates.has(category) || categoryDates.get(category)!.valueOf() < articleDate.valueOf()) {
      categoryDates.set(category, articleDate);
    }
    for (const tag of article.data.tags) {
      tagCounts.set(tag, (tagCounts.get(tag) ?? 0) + 1);
      if (!tagDates.has(tag) || tagDates.get(tag)!.valueOf() < articleDate.valueOf()) {
        tagDates.set(tag, articleDate);
      }
    }
  }

  const urls: { path: string; lastmod?: Date }[] = [
    { path: '' },
    { path: 'pesquisas/' },
    { path: 'categorias/' },
    { path: 'tags/' },
    { path: 'arquivo/' },
    { path: 'sobre/' },
    ...[...categoryCounts.entries()]
      .filter(([slug, count]) => count >= 2 && researchCategories.some((category) => category.slug === slug))
      .map(([slug]) => ({ path: `categorias/${slug}/`, lastmod: categoryDates.get(slug) })),
    ...articles.map((article) => ({
      path: `pesquisas/${article.id}/`,
      lastmod: article.data.updatedDate ?? article.data.pubDate
    })),
    ...[...tagCounts.entries()]
      .filter(([, count]) => count >= 2)
      .map(([tag]) => ({ path: `tags/${encodeURIComponent(tag)}/`, lastmod: tagDates.get(tag) }))
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map(({ path, lastmod }) => {
    const loc = escapeXml(new URL(path, origin).toString());
    const modified = lastmod ? `<lastmod>${lastmod.toISOString().slice(0, 10)}</lastmod>` : '';
    return `  <url><loc>${loc}</loc>${modified}</url>`;
  }).join('\n')}\n</urlset>\n`;

  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};
