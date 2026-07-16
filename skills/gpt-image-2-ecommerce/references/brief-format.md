# Ecommerce image brief format

Use this format to separate verified product facts from creative choices. Preserve the distinction in the final answer.

## Required fields

### Product

- `name`: Human-readable product name.
- `category`: Specific product category.
- `actual_use`: What the product really does.
- `invariants`: Observable details that generated assets must preserve.
- `included_items`: Exact box or set contents; use an empty list only when no accessories are included.

### Deliverables

Each deliverable needs:

- `id`: Stable short identifier.
- `job`: One purchase or campaign task.
- `placement`: Marketplace main image, PDP block, landing page, paid social, or another named placement.
- `aspect_ratio`: Requested ratio such as `1:1`, `4:5`, or `16:9`.
- `text_policy`: `none`, `copy_safe_area`, or `exact_user_supplied_text`.

### Verified claims

Use a list of objects with `claim` and `source`. An empty list means no performance, certification, or comparative claims may be added.

## Recommended fields

- `platform`: Marketplace, storefront, or campaign surface.
- `audience`: Intended buyer or use context.
- `reference_images`: File names or stable identifiers plus the view shown.
- `allowed_changes`: Background, light, crop, and other permitted transformations.
- `brand_direction`: Evidence-backed palette, light, and visual tone.
- `prohibited_content`: Product-specific misleading or unsafe portrayals.

## Missing information policy

Ask for a missing field only when guessing could alter product identity, included items, safety, or claims. For creative fields, choose a restrained assumption, label it, and continue.

Never turn a creative assumption into a product fact.
