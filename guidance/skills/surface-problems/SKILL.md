---
name: surface-problems
description: "A check, test or script fails: find the cause; never hide the failure to get it passing without asking."
---

# Surface problems; never hide them

- **Never soften a failure without asking:** no `|| true`, broad
  rescue, skipped test, lowered threshold or retry loop that turns a
  real failure into a pass.
- **A script that fails or prints nothing unexpectedly:** rerun it
  keeping stderr and find the cause before getting the result another
  way.
- **A failure that varies between runs** is a race or shared state to
  fix, not a flake to rerun. Call it a flake only after seeing it vary.
- **Report the failure with its literal error text**, before any
  workaround.
