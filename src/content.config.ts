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
    doi: z.string().optional(),
    sourceUrl: z.string().url(),
    reviewedBy: z.string().optional(),
    reviewedAt: z.coerce.date().optional(),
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
    if (article.editorialStatus === 'published' && (!article.reviewedBy || !article.reviewedAt)) {
      context.addIssue({
        code: 'custom',
        message: 'Published articles must include a transparent editorial review record and review date.',
        path: ['reviewedBy']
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