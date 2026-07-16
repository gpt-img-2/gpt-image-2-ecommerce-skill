# GPT Image 2 Ecommerce Skill: Product Images, Main Images & PDP Prompts

A small, product-preservation-first Skill for planning ecommerce image sets, writing production-ready GPT Image 2 prompts, and rejecting assets that change the real product.

It is designed for marketplace main images, product detail pages (PDP), white-background product photos, lifestyle scenes, feature graphics, and paid-social crops. It does **not** require an API key to plan or write prompts.

**[Browse GPT Image 2 prompt examples](https://image3.org/prompts/gpt-image-2?utm_source=github&utm_medium=repo&utm_campaign=github_gpt_image_2_ecommerce_skill&utm_content=readme_primary_library)** · **[Open the AI ecommerce main image generator](https://image3.org/ai-ecommerce-main-image?utm_source=github&utm_medium=repo&utm_campaign=github_gpt_image_2_ecommerce_skill&utm_content=readme_primary_generator)**

## Why this Skill exists

Most ecommerce prompt packs optimize for visual variety. That is useful only after the product remains correct. A polished image still fails if the model moves a logo, changes the number of buttons, invents an accessory, rewrites packaging, or adds an unsupported claim.

This Skill uses a stricter sequence:

1. Treat product references and verified facts as the source of truth.
2. Write a reusable product identity lock before writing creative prompts.
3. Give each image one job in the purchase journey.
4. Separate what may change from what must remain invariant.
5. Review product identity, composition, claims/text, and set consistency.

## What it produces

- A normalized product brief with missing facts called out.
- A product identity lock covering geometry, color, material, labels, controls, ports, and included accessories.
- A minimal asset sequence instead of a pile of near-duplicate templates.
- One complete prompt per asset, including composition, light, camera, aspect ratio, text policy, and constraints.
- A four-gate QA report with `PASS`, `REVISE`, or `REJECT` for each asset.

## Example requests

```text
Use $gpt-image-2-ecommerce to plan a six-image Amazon listing from these product references.
Keep the bottle, cap, label placement, and real color unchanged. Do not invent claims.
```

```text
Use $gpt-image-2-ecommerce to turn this Chinese product brief into a white-background main image,
one lifestyle scene, two detail images, and one ad crop. Return prompts only.
```

```text
Review these generated PDP images against the source product. Reject any image that changes
the product geometry, packaging text, accessory count, or verified facts.
```

## Repository layout

```text
skills/gpt-image-2-ecommerce/
├── SKILL.md
├── agents/openai.yaml
├── assets/brief-template.json
├── references/brief-format.md
├── references/prompt-patterns.md
├── references/qa-checklist.md
└── scripts/validate_brief.py
```

## Quick start

1. Copy `skills/gpt-image-2-ecommerce` into your agent's Skills directory or keep it as a project-local Skill.
2. Start with `assets/brief-template.json` when product facts are available as structured data.
3. Validate a completed brief:

```bash
python3 skills/gpt-image-2-ecommerce/scripts/validate_brief.py path/to/brief.json
```

4. Ask the agent to use `$gpt-image-2-ecommerce` and provide source images plus verified product facts.

The validator checks brief structure and missing invariants. It cannot confirm whether a marketing claim is legally substantiated; a human owner must verify claims and platform compliance.

See [the worked bottle example](examples/insulated-bottle.md) for the exact brief-to-plan-to-prompt output shape.

## 中文说明

这个 Skill 面向电商主图、详情页、白底图、场景图、卖点图和广告素材。它的第一目标不是“出图更炫”，而是先保证商品不走样：外形、比例、颜色、材质、标签位置、Logo、接口、配件数量和真实卖点都应以参考资料为准。

如果你只需要中文模板，可先阅读 [AI 电商商品图工作流](https://github.com/gpt-img-2/ai-image-prompt-cookbook/blob/main/prompts/zh/ecommerce-product-workflow.md)。更多可直接改写的案例见 [Image3 GPT Image 2 提示词库](https://image3.org/zh/prompts/gpt-image-2?utm_source=github&utm_medium=repo&utm_campaign=github_gpt_image_2_ecommerce_skill&utm_content=readme_zh_library)。

## References

The workflow follows current official guidance to state constraints explicitly, separate requested changes from invariants, and iterate with focused revisions:

- [OpenAI Image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- [OpenAI Cookbook: prompting guide for image generation](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide)

This is an independent community project and is not affiliated with or endorsed by OpenAI. GPT and OpenAI are trademarks of OpenAI.

## Contributing

Please add evidence-backed workflow improvements, reproducible failure cases, or QA checks—not large batches of near-duplicate prompt templates. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
