# Ecommerce image QA checklist

Review the source references beside the generated asset. Do not grade from memory.

## Gate 1: Product identity

- Silhouette, proportions, count, and orientation match the supported reference view.
- Real colors, materials, finish, transparency, and texture remain plausible and accurate.
- Labels, logos, seams, controls, openings, ports, and distinctive marks stay in the correct locations.
- Packaging structure and included-item count are unchanged.
- The model has not invented unseen rear or internal structure.

Reject the asset for product substitution, changed geometry, missing/extra items, or a fabricated product feature.

## Gate 2: Composition and job

- The image performs its one assigned job without competing messages.
- Subject occupancy, crop, visual hierarchy, and copy-safe area fit the placement.
- Scale, contact, shadow, reflection, and light direction are physically coherent.
- Props provide context without implying that they are included in the purchase.
- The platform crop will not remove the product or required safe area.

Revise when the product is accurate but hierarchy, crop, or scene logic is weak.

## Gate 3: Text, claims, and factual integrity

- Any factual message appears in the verified-claims list and retains its meaning.
- Exact packaging text and logos match the source; otherwise they should not be generated.
- No fabricated certification, award, review score, measurement, compatibility, ingredient, or performance result appears.
- No visualization implies a medical, safety, environmental, or comparative benefit that lacks evidence.

Reject fabricated facts. Move unreliable generated copy to downstream typography.

## Gate 4: Cross-set consistency

- Product color, geometry, material, labels, and included items remain stable across the set.
- Brand palette, contrast, light quality, background treatment, and camera language feel intentional.
- Asset jobs are complementary rather than duplicate.
- The sequence answers identification, context, evidence, fit, and acquisition questions with no unnecessary filler.

## Review output

Use one row per asset:

| Asset | Status | Evidence checked | Problems | Exact revision or rejection reason |
| --- | --- | --- | --- | --- |

Statuses:

- `PASS`: All four gates pass.
- `REVISE`: Product and facts are sound; a focused correction can fix the asset.
- `REJECT`: Product identity, included items, claims, or safe use are materially wrong.
