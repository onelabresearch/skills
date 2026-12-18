# One Lab Skills

Cardinal is One Lab’s market data platform for trading card collectors.
Use the public skill to look up prices for free. One Lab partners can
[install the content skills](#create-cardinal-content) to make posts and graphics.

## Look up prices

Install [Cardinal](public/skills/public-api/SKILL.md) with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add onelabresearch/skills --skill public-api
```

Or paste this into an agent with web access.

> Read https://raw.githubusercontent.com/onelabresearch/skills/main/public/skills/public-api/SKILL.md and compare the latest Cardinal reference closes for 1999 Pokémon Game Charizard #4 First Edition Holo in English, PSA 9 and PSA 10. Include dates and source links.

The [public pricing API](https://onelab.im/cardinal/agent-doc.txt) requires no account or key. It covers catalog matches, latest reference closes, and price history. It does not provide completed sales.

You can also [download the skill](https://raw.githubusercontent.com/onelabresearch/skills/main/public/skills/public-api/SKILL.md) and save it as `public-api/SKILL.md` in your agent’s skills directory.

## Create Cardinal content

This repository is public. The skills CLI hides skills with `metadata.internal: true`
from default discovery. Anyone can read them on GitHub. Keep private briefs,
unreleased details, photos and drafts outside this repository.

| One Lab skill | Use it for |
| --- | --- |
| [cardinal-brand](internal/skills/cardinal-brand/SKILL.md) | X posts, captions, launch copy and editorial review |
| [cardinal-design-system](internal/skills/cardinal-design-system/SKILL.md) | Editorial PNGs, image direction, marks, colors and typography |
| [cardinal-instagram](internal/skills/cardinal-instagram/SKILL.md) | Three offline layouts for verified USD sales with real slab photos |

Run this in your agent’s project to install all three skills from GitHub.
Keep the complete folders so the templates, logo and rendering scripts travel
with the instructions.

```sh
INSTALL_INTERNAL_SKILLS=1 npx skills add onelabresearch/skills --skill cardinal-brand cardinal-design-system cardinal-instagram
```

Try asking your agent to “Use cardinal-brand and cardinal-design-system to
make a collector tip about checking the edition before comparing grades.
Return an X post, a portrait graphic and alt text. Keep everything local.”

Preview the [wide graphic](examples/wide.png) and [portrait graphic](examples/portrait.png).
The design skill includes a Playwright renderer. Its CSS uses system fallbacks
when Cardinal fonts are unavailable.

## Refresh the design assets

From this repository, point Bun at a trusted Cardinal app checkout. The sync
executes its TypeScript design config. Agents using the resulting skill need
only the skill directory.

```sh
export CARDINAL_DIR=../ctf/projects/cardinal
bun scripts/sync-cardinal.ts
bun scripts/sync-cardinal.ts --check
bun test
```

Use `--source /path/to/projects/cardinal` to override `CARDINAL_DIR`.
The script selects desktop theme and typography tokens from `config/design.ts`,
follows their CSS dependencies and extracts the single path from
`src/lib/design-system/primitives/CardinalMark.svelte`. Review the diff in
`internal/skills/cardinal-design-system/assets/`. Check mode exits nonzero
for missing or stale assets and leaves files untouched.

The sync preserves editorial instructions, examples and the standalone
Instagram sale template, which has its own Geist type and palette.
Refresh copied installations after syncing. Symlinked installations follow
the checkout automatically.

## License

The skill files are available under the [MIT License](LICENSE). This license does not grant rights to third-party data or trademarks.
