# vickar.github.io

My portfolio website: https://vickar.github.io

## How a change reaches the live site

`push to main` → **check** → **deploy**

| Part | In this repo | What it teaches |
|---|---|---|
| Trigger | `on:` | When automation runs: push, pull request or a manual button |
| Job | `check`, `deploy` | A group of steps on a fresh machine |
| Step | `uses:` or `run:` | A ready-made action, or your own command |
| Gate | `needs: check` | Deploy only when the checks pass |
| Permissions | `permissions:` | Give each job only what it needs |

**CI** (continuous integration) checks every change. **CD** (continuous deployment) publishes it.

Use it when a check or release step repeats, or when a mistake would reach users.

## Try it

1. Run the checks locally: `python3 scripts/check_site.py`
2. Create a branch, change the link `#work` to `#wrok`, and open a pull request.
3. Watch `check` fail in the **Actions** tab. Nothing gets deployed.
4. Fix it, push again, and watch it pass. Merge to publish.
