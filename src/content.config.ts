import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/pesquisas' }),
  schema: z.object({
    title: z.string().min(12),
    description: z.string().min(40).max(180),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    authors: z.array(z.string()).default([]),
    category: z.string().min(2),
    tags: z.array(z.string()).default([]),
    sourceType: z.enum(['original-study', 'systematic-review', 'meta-analysis', 'review', 'dataset', 'preprint', 'report']),
    evidenceStatus: z.enum(['peer-reviewed', 'preprint', 'official-report', 'evidence-uncertain']),
    editorialStatus: z.enum(['discovered', 'metadata-checked', 'synthesis-draft', 'in-review', 'approved', 'published', 'correction-needed']),
    editorialOrigin: z.enum(['scientific-discovery', 'internet-trend', 'community-question', 'news-event']).optional(),
    trendSourceUrl: z.string().url().optional(),
    trendObservedAt: z.coerce.date().optional(),
    doi: z.string().optional(),
    sourceUrl: z.string().url(),
    reviewedBy: z.string().optional(),
    reviewedAt: z.coerce.date().optional(),
    humanReviewedBy: z.string().trim().min(3).refine(
      (value) => !/(\b(?:ai|ia)\b|intelig[eê]ncia artificial|artificial intelligence|revis[aã]o assistida|autom[aá]tic[oa])/i.test(value),
      'This field must identify a human reviewer, not an AI or automated process.'
    ).refine(
      (value) => !/^(respons[aá]vel editorial|equipe editorial|editorial)$/i.test(value.trim()),
      'Use the human reviewer’s name, not a generic role or team label.'
    ).optional(),
    humanReviewedAt: z.coerce.date().optional(),
    citations: z.array(z.object({
      title: z.string(),
      url: z.string().url(),
      doi: z.string().optional()
    })).default([]),
    recommendations: z.array(z.object({
      name: z.string().min(2),
      purpose: z.string().min(10),
      url: z.string().url(),
      relationship: z.enum(['affiliate', 'editorial']),
      rationale: z.string().min(20),
      alternatives: z.array(z.string()).default([]),
      lastChecked: z.coerce.date().optional()
    })).default([])
  }).superRefine((article, context) => {
    if (article.editorialStatus === 'approved' || article.editorialStatus === 'published') {
      if (!article.humanReviewedBy) {
        context.addIssue({
          code: 'custom',
          message: 'Approved or published articles require a named human reviewer in humanReviewedBy.',
          path: ['humanReviewedBy']
        });
      }
      if (!article.humanReviewedAt) {
        context.addIssue({
          code: 'custom',
          message: 'Approved or published articles require a human review date in humanReviewedAt.',
          path: ['humanReviewedAt']
        });
      }
    }
    if (article.editorialOrigin === 'internet-trend' && !article.trendSourceUrl) {
      context.addIssue({
        code: 'custom',
        message: 'Trend-driven articles must record the public trend source URL.',
        path: ['trendSourceUrl']
      });
    }
    if (article.editorialOrigin === 'internet-trend' && !article.trendObservedAt) {
      context.addIssue({
        code: 'custom',
        message: 'Trend-driven articles must record the date the trend was observed.',
        path: ['trendObservedAt']
      });
    }
    for (const recommendation of article.recommendations) {
      if (recommendation.relationship === 'affiliate' && !recommendation.lastChecked) {
        context.addIssue({
          code: 'custom',
          message: 'Affiliate recommendations must include a lastChecked date.',
          path: ['recommendations']
        });
      }
    }
  })
});

export const collections = { articles };
