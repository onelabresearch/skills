# One Lab Skills

Use Cardinal with an AI agent to look up graded cards and sealed products or draft copy in Cardinal’s voice.

## Look up prices

Install [Cardinal](skills/cardinal/SKILL.md) with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add onelabresearch/skills --skill cardinal
```

Or paste this into an agent with web access.

> Read https://raw.githubusercontent.com/onelabresearch/skills/main/skills/cardinal/SKILL.md and compare the latest Cardinal reference closes for 1999 Pokémon Base Set Unlimited Charizard #4 in English, PSA 9 and PSA 10. Include dates and source links.

The [public pricing API](https://onelab.im/cardinal/agent-doc.txt) requires no account or key. It covers catalog matches, latest reference closes, and price history. It does not provide completed sales.

## Write in Cardinal’s voice

Install [Cardinal Brand](skills/cardinal-brand/SKILL.md) for X posts and product announcements.

```sh
npx skills add onelabresearch/skills --skill cardinal-brand
```

> Draft one Cardinal post for X explaining why a new sale may leave the daily price chart unchanged.

## License

The skill files are available under the [MIT License](LICENSE). This license does not grant rights to third-party data or trademarks.
