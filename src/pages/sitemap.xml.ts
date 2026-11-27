import type { APIRoute } from 'astro';

const site = 'https://2exlab.github.io';
const paths = ['/',];

export const GET: APIRoute = ({ site: configuredSite }) => {
  const origin = configuredSite ?? new URL(site);
  const urls = paths.map((path) => {
    const loc = new URL(`/2ex-lab${path}`, origin).toString();
    return `  <url><loc>${loc}</loc></url>`;
  }).join('\n');
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
};