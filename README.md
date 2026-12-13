# One Lab Skills

Use Cardinal with an AI agent to look up graded cards and sealed products for free.

## Look up prices

Install [Cardinal](public/skills/public-api/SKILL.md) with the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add onelabresearch/skills --skill public-api
```

Or paste this into an agent with web access.

> Read https://raw.githubusercontent.com/onelabresearch/skills/main/public/skills/public-api/SKILL.md and compare the latest Cardinal reference closes for 1999 Pokémon Game Charizard #4 First Edition Holo in English, PSA 9 and PSA 10. Include dates and source links.

The [public pricing API](https://onelab.im/cardinal/agent-doc.txt) requires no account or key. It covers catalog matches, latest reference closes, and price history. It does not provide completed sales.

You can also [download the skill](https://raw.githubusercontent.com/onelabresearch/skills/main/public/skills/public-api/SKILL.md) and save it as `public-api/SKILL.md` in your agent’s skills directory.

## Internal skills

[Cardinal Brand](internal/skills/cardinal-brand/SKILL.md) is for One Lab’s editorial work. Internal skills are open source and hidden from default skills CLI discovery.

## License

The skill files are available under the [MIT License](LICENSE). This license does not grant rights to third-party data or trademarks.
