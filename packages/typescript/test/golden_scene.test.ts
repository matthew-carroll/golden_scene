import assert from "node:assert/strict";
import test from "node:test";

import { GOLDEN_SCENE_VERSION } from "../src/index.js";

test("exports package version", () => {
  assert.equal(GOLDEN_SCENE_VERSION, "0.0.1");
});
