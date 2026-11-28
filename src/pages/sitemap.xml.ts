import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';

const origin = 'https://2exlab.github.io';

export const GET: APIRoute = async () => {
  const articles = await getCollection('articles', ({ data }) => data.editorialStatus === 'published');
  const categorySlugs = [
    'dupla-excepcionalidade-2e', 'altas-habilidades-superdotacao', 'autismo', 'tdah',
    'dislexia-e-aprendizagem', 'coordenacao-e-desenvolvimento-motor', 'linguagem-e-comunicacao',
    'tourette-e-tiques', 'neurociencia-e-cognicao', 'identificacao-avaliacao-e-diagnostico',
    'educacao-e-praticas-pedagogicas', 'saude-mental-e-bem-estar', 'vida-adulta-e-envelhecimento',
    'inclusao-acessibilidade-e-direitos', 'genetica-e-fatores-biologicos',
    'interseccionalidade-e-diversidade', 'tecnologia-assistiva-e-ia-de-suporte'
  ];
  const tags = [...new Set(articles.flatMap((article) => article.data.tags))];
  const paths = [
    '', 'pesquisas/', 'categorias/', 'tags/',
    ...categorySlugs.map((slug) => `categorias/${slug}/`),
    ...articles.map((article) => `pesquisas/${article.id}/`),
    ...tags.map((tag) => `tags/${encodeURIComponent(tag)}/`)
  ];
  const urls = paths.map((path) => {
    const loc = new URL(path, origin).toString();
    return `  <url><loc>${loc}</loc></url>`;
  }).join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};