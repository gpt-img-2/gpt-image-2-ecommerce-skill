# Contributing

Contributions should make the workflow more reliable for real ecommerce work.

Good contributions include:

- A reproducible product-consistency failure and a focused correction pattern.
- A new QA check tied to a real marketplace or PDP failure mode.
- A clearer brief field that prevents unsupported assumptions.
- A validator improvement with both valid and invalid test cases.

Please do not submit scraped prompt dumps, near-duplicate style templates, unverifiable marketing claims, or examples that misuse protected brands or identities.

Before opening a pull request:

```bash
python3 skills/gpt-image-2-ecommerce/scripts/validate_brief.py \
  skills/gpt-image-2-ecommerce/assets/brief-template.json
python3 /path/to/skill-creator/scripts/quick_validate.py \
  skills/gpt-image-2-ecommerce
```

Explain the user problem, the failure in the current workflow, and how the change can be verified.
