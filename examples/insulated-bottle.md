# Worked example: product-preserving bottle image set

This compact example shows the expected reasoning and output shape. It intentionally proposes two assets because the brief does not contain enough verified facts for feature or performance graphics.

## Known facts

- Product: reusable insulated drink bottle.
- References: one front three-quarter view and one side view.
- Observable identity: straight cylindrical body, slightly tapered shoulder, matte dark green finish, black screw cap, one metal carry loop, small vertical lower-front logo.
- Included items: one bottle and its attached cap.
- Verified marketing claims: none supplied.

## Missing facts and safe decision

No dimensions, capacity, temperature-retention duration, material composition, certification, or sustainability evidence was supplied. The image set must not express or imply any of those claims.

## Product identity lock

```text
Use the supplied front and side product references as the only source of truth for the bottle. Preserve the straight cylindrical body, slightly tapered shoulder, original proportions, matte dark green finish, black screw cap, single metal carry loop, and small vertical logo centered on the lower front. The set contains one bottle with one attached cap; it has no straw or extra accessory. Do not redesign the bottle, move or rewrite the logo, change the cap, add an accessory, infer an unseen interior, or introduce dimensions, capacity, temperature-retention, material, certification, or sustainability claims. The only allowed changes are background, lighting, crop, and camera angle within the supplied views.
```

## Minimal asset plan

| Asset | Job | Placement | Ratio | Why it earns a place |
| --- | --- | --- | --- | --- |
| `hero-white` | Identify the exact bottle | Product page hero | 1:1 | Buyers need a clean, accurate product view first. |
| `commute-context` | Show plausible carry scale | PDP context block | 4:5 | Adds use context without requiring unsupported performance claims. |

A material close-up, capacity graphic, and hot/cold claim are excluded until the owner supplies evidence.

## Production prompt: white-background hero

```text
Use the supplied front and side product references as the only source of truth for the bottle. Preserve the straight cylindrical body, slightly tapered shoulder, original proportions, matte dark green finish, black screw cap, single metal carry loop, and small vertical logo centered on the lower front. The set contains one bottle with one attached cap; it has no straw or extra accessory. Do not redesign the bottle, move or rewrite the logo, change the cap, add an accessory, infer an unseen interior, or introduce dimensions, capacity, temperature-retention, material, certification, or sustainability claims.

Create a clean ecommerce hero image whose only job is immediate product identification. Show the complete bottle in the supported front three-quarter view, centered, occupying about 78% of a square frame. Use a plain opaque white background, soft controlled studio lighting, crisp accurate edges, and one subtle physically plausible contact shadow. Render the real matte dark green finish without increasing gloss or saturation. No props, liquid, condensation, text, badge, border, watermark, hand, or extra item. Output 1:1.
```

## Production prompt: commute context

```text
Use the supplied front and side product references as the only source of truth for the bottle. Preserve the straight cylindrical body, slightly tapered shoulder, original proportions, matte dark green finish, black screw cap, single metal carry loop, and small vertical logo centered on the lower front. The set contains one bottle with one attached cap; it has no straw or extra accessory. Do not redesign the bottle, move or rewrite the logo, change the cap, add an accessory, infer an unseen interior, or introduce dimensions, capacity, temperature-retention, material, certification, or sustainability claims.

Place the bottle upright in the exterior side pocket of a plain commuter backpack on a quiet train-platform bench. The bottle remains the primary subject and is not obscured. Preserve plausible scale, fabric contact, shadow, and morning daylight direction. The backpack establishes context only and must not look included with the product. Keep the upper-right area visually quiet for later typography, but render no copy, numbers, icons, badges, or performance effects. Output 4:5.
```

## QA and rejection conditions

Both assets must be checked beside the references. Reject either asset if the body tapers differently, the dark green changes materially, the loop count changes, the cap gains a straw or button, the logo moves or becomes invented text, or any performance claim appears.

Revise—rather than reject—an otherwise accurate asset when the square crop is weak, the contact shadow floats, the backpack obscures the bottle, or the copy-safe area is unusable.
