# One Lab Skills

Cardinal is One Lab’s market data platform for trading card collectors.
Use the public skill for price lookups. One Lab partners can
[install the content skills](#create-cardinal-content) to make posts and graphics.

## Look up prices

**Paste this into an agent with web access for a one-time lookup.**

> Read and follow https://onelab.im/cardinal/agent-doc.txt for pricing.

The agent will ask what to price. You can also append a question.
For example, “Compare PSA 9 and PSA 10 for 1999 English Pokémon Base Set
1st Edition Charizard #4.”

**For repeat lookups, give your agent this installation prompt.**

> Install the public-api skill from https://github.com/onelabresearch/skills for Cardinal card and sealed product pricing. Ask me what to price.

Or install [public-api](public/skills/public-api/SKILL.md) with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add onelabresearch/skills --skill public-api
```

The skill uses the [pricing guide](https://onelab.im/cardinal/agent-doc.txt)
for identification, dated reference prices and history. For completed sales, use the [Cardinal app](https://cardinal.onelab.im/).
If the API asks for sign-in, the agent should report the lookup as unavailable.
Never paste credentials into a chat.

## Create Cardinal content

Copy the prompt for the job. Each skill works on its own.

### Choose a graphic style

An explicit style takes priority over the platform.

| Style | Skill | Default use |
| --- | --- | --- |
| Twitter / X | [cardinal-twitter](internal/skills/cardinal-twitter/SKILL.md) | Cream background, minimal charts and rankings |
| UI dark | [cardinal-design-system](internal/skills/cardinal-design-system/SKILL.md) | Instagram editorial graphics with a dark dot grid |
| UI light | [cardinal-ui-light](internal/skills/cardinal-ui-light/SKILL.md) | On request, pale dot grid and white panels |

Install all three together with their templates.

```sh
INSTALL_INTERNAL_SKILLS=1 npx skills add onelabresearch/skills --skill cardinal-twitter cardinal-design-system cardinal-ui-light
```

### TikTok remixes

Anyone can install this skill by name. Rendering requires Python 3.9+ and FFmpeg with ffprobe, libx264, AAC and drawtext. The agent chooses and checks each crop before export.

> Install the full [tiktok-remix](https://github.com/onelabresearch/skills/tree/main/internal/skills/tiktok-remix) folder including scripts/remix.py. Clean the app UI from my clips, stitch the reveals and reactions, keep original sound and creator credit, and check the vertical MP4 before returning it.

```sh
npx skills add onelabresearch/skills --skill tiktok-remix
```

### Instagram sale posts

> Install https://github.com/onelabresearch/skills/tree/main/internal/skills/cardinal-instagram including SKILL.md and sale.html. Read the skill and ask me for a graded card photo and verified sale details. Use the built-in layouts to make a 1080 × 1440 Instagram PNG and caption for review.

### Brand voice and captions

> Install https://github.com/onelabresearch/skills/tree/main/internal/skills/cardinal-brand and read SKILL.md. Ask me for a topic and channel, then draft a Cardinal post or caption for review.

### Dark UI graphics

> Install the full https://github.com/onelabresearch/skills/tree/main/internal/skills/cardinal-design-system folder including assets and scripts. Read SKILL.md and ask me for a topic and format. Make a branded PNG with alt text.

Preview the [wide graphic](examples/wide.png) and [portrait graphic](examples/portrait.png).
The design skill includes a Playwright renderer. Its CSS uses system fallbacks
when Cardinal fonts are unavailable.

### Install with the CLI

The repository is public. The CLI hides internal skills from default discovery.
Keep private briefs, photos and drafts outside this repository.

```sh
INSTALL_INTERNAL_SKILLS=1 npx skills add onelabresearch/skills --skill cardinal-instagram
```

For captions or a single style, replace `cardinal-instagram` with `cardinal-brand` or a skill name from the table.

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
