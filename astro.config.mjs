import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://2exlab.github.io',
  base: process.env.ASTRO_BASE ?? '/',
  trailingSlash: 'always',
  output: 'static'
});