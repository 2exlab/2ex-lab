import { defineConfig } from 'astro/config';

// ASTRO_BASE allows pull-request previews to live under a nested Pages path.
export default defineConfig({
  site: 'https://2exlab.github.io',
  base: process.env.ASTRO_BASE ?? '/',
  trailingSlash: 'always',
  output: 'static'
});