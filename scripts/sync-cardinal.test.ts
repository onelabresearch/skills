import { expect, test } from "bun:test";
import { cp, mkdir, mkdtemp, readFile, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";

test("sync updates only generated assets and check never writes", async () => {
  const root = await mkdtemp(join(tmpdir(), "cardinal-sync-"));
  try {
    const script = join(root, "scripts/sync-cardinal.ts");
    const skill = join(root, "internal/skills/cardinal-design-system");
    const assets = join(skill, "assets");
    await mkdir(join(root, "scripts"));
    await cp(join(import.meta.dir, "sync-cardinal.ts"), script);
    await cp(join(import.meta.dir, "../internal/skills/cardinal-design-system"), skill, { recursive: true });
    const css = await readFile(join(assets, "cardinal.css"), "utf8");
    const tokens = Object.fromEntries([...css.matchAll(/--([\w-]+): (.+);/g)].map(m => [m[1], m[2]]));
    await mkdir(join(root, "config"));
    const primitives = join(root, "src/lib/design-system/primitives");
    await mkdir(primitives, { recursive: true });
    const mark = join(primitives, "CardinalMark.svelte");
    await writeFile(mark, '<svg viewBox="0 0 5 5"><path d="M0 0H5V5Z"/></svg>');
    const config = join(root, "config/design.ts");
    await writeFile(config, `export const design = {
      theme: {root: ${JSON.stringify(tokens)}}, typography: {root: {fg:"#123456",private:"omit"}}
    }`);
    const run = (...args: string[]) => Bun.spawnSync([process.execPath, script, "--source", root, ...args]).exitCode;
    const read = (name: string) => readFile(join(assets, name), "utf8");
    expect(run("--check")).toBe(1);
    expect(await read("cardinal.css")).toBe(css);
    expect(run()).toBe(0);
    expect(run("--check")).toBe(0);
    expect(await read("cardinal.css")).toContain("--fg: #123456;");
    expect(await read("cardinal.css")).not.toContain("omit");
    const svg = await read("mark.svg");
    expect(svg).toContain('viewBox="0 0 5 5" fill="#123456"');
    await writeFile(mark, "<svg/>");
    expect(run()).not.toBe(0);
    expect(await read("mark.svg")).toBe(svg);
  } finally {
    await rm(root, { recursive: true });
  }
});
