# Skills

`oae-metadata/` is a skill that lets an AI tool draft an OAE metadata file from a researcher's
documents and data files. Researchers find it through the docs site
([Drafting Metadata with AI](https://schema.oaedata.org/ai-skill/)). This page is for
maintainers. It replaces the architecture proposal that used to sit in the skill folder.

## What the skill does

The AI tool writes a metadata JSON and a short report of gaps, uncertain values and conflicts
between sources. The researcher imports the JSON into the Metadata Builder, finishes it there and
exports the final file. The skill never fills a required field its sources don't support; missing
values go in the report.

Before drafting, it has the researcher state a plan: which of project, experiment and dataset metadata
they want, what each experiment and dataset is in a few words, the project and experiment IDs, and
which files belong to each item. It shows the plan back as a table for the researcher to confirm. It never picks the experiments or makes up an ID itself. One project's
documents gave drafts with 3 to 12 experiments when it did. A request that states the whole plan is
drafted without questions.

## Layout

The repo holds only what is specific to drafting:

```
oae-metadata/
  SKILL.md                    workflow
  references/
    builder-handoff.md        import modes, what the Metadata Builder drops
    report-format.md          report template
    oap-xml-mapping.md        OAPMetadata (OCADS) XML to OAE fields
  scripts/validate.py         validator, Python standard library only
```

`just build-skill` (`scripts/build_skill.py`) assembles the skill people install. It adds what the
AI tool should read from the same sources people do, so none of it is written twice:

```
  assets/oae_data_protocol.schema.json    the published JSON Schema
  references/docs/                        hand-written docs pages from src/docs/files/, links made absolute:
    metadata-format.md, projects-experiments.md, datasets.md, variables.md, instruments-calibration.md
    vocabulary-values.md                  what each enum value means, generated from the schema
```

The AI tool reads class definitions straight from the JSON Schema. A version with a generated
markdown file per class did no better in evals. Guidance on choosing classes lives in the docs pages
above; improve it there and the skill picks it up.

Change `builder-handoff.md` when the Metadata Builder's import or parsing rules change; it was
written from `applyImport.ts`, `parseEntity.ts` and `conditionalFields.ts` in `oae-metadata-builder`.

## The validator

`scripts/validate.py` checks a draft against the published JSON Schema and reports structural errors
separately from gaps (required fields that are absent). It:

- validates each experiment, dataset, variable and pH calibration against the one class the Metadata
  Builder would pick, so errors name the right class
- applies the Metadata Builder's fix for the `simulation_type` rule (issue #25)
- checks bounding boxes the way the Metadata Builder does, and prints each one in words
- uses only the standard library, because many researchers' machines and most sandboxes have no
  `jsonschema` package

`tests/test_skill_validate.py` compares its verdicts with `jsonschema` and fails if the schema starts
using a keyword it doesn't implement.

## Publishing

The docs build (`scripts/mkdocs_hooks.py`) assembles the skill and publishes it as plain files at
`https://schema.oaedata.org/skill/` and as `https://schema.oaedata.org/oae-metadata.zip`, beside each
docs page as markdown and an index at `https://schema.oaedata.org/llms.txt`. An AI tool that can
read web pages needs only the URL of `SKILL.md`. The zip installs into `~/.claude/skills/` or uploads
to the Claude apps.

`.claude-plugin/marketplace.json` makes this repo a Claude Code plugin marketplace named `oae-data`.
Its one plugin is the `skill/` folder on the `gh-pages` branch, with no version set, so each docs
deploy is a new plugin version. Auto-update is off for third-party marketplaces until the user turns
it on.

The build writes the schema version to `version.txt` in the skill. `validate.py` compares an
installed copy's schema version with `https://schema.oaedata.org/skill/version.txt` and prints one
of three lines: latest, out of date, or not checked (no network). If the site is blocked it reads
the same file from the `gh-pages` branch on raw.githubusercontent.com, which Claude's code sandbox
could reach when the site was not (one test, 2026-11-23). It does so for `--check-update`,
which `SKILL.md` asks the AI tool to run first, and at the end of every validation run, so the result
does not depend on that first step. On "out of date" the AI tool drafts from the live files on the
site and tells the researcher to replace their copy; on "not checked" the report says so. A saved
copy with no network access cannot know it is stale; the Metadata Builder's import is the backstop.

The build also writes `https://schema.oaedata.org/oae-metadata.plugin`: the same skill under
`skills/oae-metadata/` with a `.claude-plugin/plugin.json`. Claude in the apps can offer that file
for a one-click install; it cannot add a marketplace to the user's account from a chat.

`skills/install.md` is a setup guide written for an AI tool: it asks the researcher what they need and
recommends the link, the zip or the plugin. The docs build publishes it at
`https://schema.oaedata.org/skill/install.md`, outside the zip. The docs page's quick-start prompt
points to it.

The zip also uploads as a skill on chatgpt.com, and ChatGPT installed it from its address when asked
(tested 2026-11-22). Claude, asked the same, saved only `SKILL.md`, which is why the setup guide
tells an AI tool not to do that. No other OpenAI packaging is set
up.

## Evaluation

Eval cases use third-party project documents and curated reference metadata, so they are kept
outside this repo. The method:

- Each case gives the AI tool real source files and compares its draft with an answer key built
  from what those files support: expected facts, and fields the files cannot supply.
- Each case runs with the skill and with only the JSON Schema, which is what a researcher can do
  without the skill.
- Scoring counts structural errors, values filled in fields the sources cannot supply, and expected
  facts found.

With only the schema, drafts validated but filled required fields with invented values (coordinates,
removal potentials, QC steps) in every run. With the skill, they did not.

The plan step is tested in conversation. A second model plays the researcher from a fact sheet (what
they want, the IDs, one file held back until asked) and talks to the AI tool until the draft is written.
Scripts then check that the draft holds exactly the listed experiments, validates, invents nothing, and
that nothing was drafted before the plan was stated.

## Not done yet

- Results on models other than Claude Sonnet, and on other AI tools. [Inspect AI](https://inspect.aisi.org.uk/)
  with `inspect_swe` can run the same cases against Claude Code and Codex with Python scorers; move
  the evals there when that comparison is needed.
- NetCDF input.
- Updating part of an existing experiment or dataset. The Metadata Builder's import replaces an
  experiment whole and always adds datasets.
