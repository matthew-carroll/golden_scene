<div align="center">
  <h1>GoldenScene for TypeScript</h1>

  <p>Framework-agnostic golden scenes and failure triage for Playwright and Vitest Browser Mode.</p>

  <p>
    <a href="ARCHITECTURE.md">TypeScript Architecture</a> ·
    <a href="https://github.com/matthew-carroll/golden_scene/blob/main/ARCHITECTURE.md">Core Architecture</a>
  </p>
</div>

> **Status:** Early placeholder release (`0.0.1`) reserving the `golden-scene` package on npm.

## Why GoldenScene for TypeScript?

Web UI frameworks are split across React, Vue, Svelte, Angular, Solid, and plain HTML, but visual capture has converged on **Playwright** and **Vitest Browser Mode**.

Built-in `toHaveScreenshot()` and `toMatchScreenshot()` still work one PNG at a time, scatter `-expected`/`-actual`/`-diff` files on failure, and drop no structured browser/OS metadata into the PNG. Teams either hand-maintain "sticker sheet" gallery routes (losing per-component diffing) or pay for hosted snapshot SaaS just to get clean visual review.

**GoldenScene for TypeScript** plugs directly into Playwright and Vitest Browser Mode so one toolkit serves every web framework:

- **Framework-agnostic capture** via Playwright's existing `page.screenshot()` and `locator.screenshot()`.
- **Multi-state `Gallery` and interaction `Timeline` scenes** inside one PNG, with independent per-item diffing.
- **Single-file 2×2 failure scenes** replacing fragmented `-expected`/`-actual`/`-diff` folders.
- **Embedded OpenGolden metadata** tracking `hostOs`, browser engine, viewport, device pixel ratio, `colorScheme`, and `locale`.

## npm Packages

| Package | Responsibility |
| --- | --- |
| `golden-scene` | Primary package (currently `0.0.1` placeholder): pure-TypeScript scene compositing, layouts, pixel & severity diffing, 2×2 `FailureScene`, extraction CLI/API, and `open-golden` metadata I/O. |
| `@golden-scene/playwright` *(planned)* | Playwright Test fixtures, `Gallery` / `Timeline` scene builders, and `expect(scene).toMatchGoldenScene(...)` matcher. |
| `@golden-scene/vitest` *(planned)* | Vitest Browser Mode integration reusing Playwright capture primitives and Vitest snapshot update flags (`-u`). |

## Conceptual API Preview

```ts
// Blueprint illustration — API subject to refinement during Phase 1.
import { test, expect } from "@golden-scene/playwright";

test("checkout button states", async ({ page, goldenGallery }) => {
  await page.goto("/components/checkout-button");

  const scene = await goldenGallery("Checkout Button", { layout: "row" })
    .capture("default", page.getByTestId("checkout-btn"))
    .act(async () => {
      await page.getByTestId("checkout-btn").hover();
    })
    .capture("hover", page.getByTestId("checkout-btn"))
    .withColorScheme("dark")
    .capture("dark_default", page.getByTestId("checkout-btn"))
    .build();

  await expect(scene).toMatchGoldenScene("checkout-button.png");
});
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the planned npm workspace layout, pure-TS PNG/text compositing approach, and Playwright/Vitest adapter details.
