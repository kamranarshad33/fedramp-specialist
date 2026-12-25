/**
 * Runs FedRAMP's own page generator, without building the website.
 *
 *   bun run build_corpus.ts <path to FedRAMP/2026 tools/>
 *
 * Called by build_pages.py. The calls and their order follow
 * tools/scripts/build.ts in FedRAMP/2026, minus the Zensical step that turns
 * the markdown into HTML. If a build fails after FedRAMP changes its tooling,
 * compare this file with that one first.
 */
const scripts = `${process.argv[2]}/scripts`;
const { loadToolConfig } = await import(`${scripts}/config.ts`);
const { deploy } = await import(`${scripts}/deploy.ts`);
const { buildSources } = await import(`${scripts}/build-sources.ts`);
const { buildLlmExports } = await import(`${scripts}/build-llms.ts`);
const { buildMarkdown } = await import(`${scripts}/build-markdown.ts`);

const config = await loadToolConfig();
await deploy({ clearHtml: false });
const profiles = await buildSources(config);
await buildLlmExports(config);
const summary = await buildMarkdown(config, profiles);
console.log(`generated ${summary.artifactCount} rule pages`);
