# Drafting Metadata with AI

Most of the information needed to create compliant metadata files for the OAE Data Protocol is already written down somewhere: in a project plan, a
monitoring report, or the raw data files themselves.
AI tools such as Claude or ChatGPT can read these
project documents and, with sufficient guidance, write a first draft of
your [metadata file](metadata-format.md).

This guide walks you through how to best draft metadata with AI, so that you can then import your drafted metadata file into the
[Metadata Builder](metadata-builder.md) to review and prepare it for submission to the OAE Data Commons or a data repository hosting your datasets.

!!! tip "Quick start"
    Paste this into Claude or ChatGPT, and it will walk you through the setup that fits you:

    > Help me set up the oae-metadata skill so that we can draft metadata files together that
    > follow the OAE Data Protocol. See https://schema.oaedata.org/skill/install.md

    It may ask your permission to save the skill for future chats. Once it is set up, attach your
    files and ask for a draft.

For AI to effectively draft OAE metadata, it needs to know how the OAE Data Protocol is structured,
which types of values each field in the metadata accepts, and when to leave a field empty. To make
this process easier for researchers, we've developed an
**[agent skill](https://github.com/submarine-mrv/oae-data-protocol/tree/main/skills/oae-metadata)**
that can be imported into your local AI workflow to ensure your AI tool is able to work effectively
with the OAE Data Protocol. For more background on agent skills, see Anthropic's documentation on
[using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

## How it works

With the oae-metadata skill installed, your AI tool will automatically recognize any question about standardizing OAE datasets, or the OAE Data Protocol, ask you for any appropriate project documentation, and guide you through the process of creating a protocol-compliant metadata file.

Before it drafts anything, your AI tool asks what you want: project, experiment or dataset metadata, a
few words on what each experiment and dataset is, and their IDs. It then shows you a table of what it
will draft, with the files it will use for each item, for you to confirm or correct. It drafts only what
you listed.

The final output at the end of the process is two files:

- a metadata file (JSON) containing the project, experiments and datasets you asked for
- a short report listing the required fields it could not find, values it was unsure of, and places
  where your sources disagree

The skill instructs the AI tool not to guess. A required field it cannot find is left empty and
listed in the report, for you to complete in the Metadata Builder.

!!! warning "If your AI tool says it could not run the validator"
    The skill includes a validator that checks each draft against the schema before you get it. If
    Claude or ChatGPT tells you it could not run the validator, the skill is not fully installed.
    Install it manually, [from a zip file](#manually-from-a-zip-file) or
    [from a plugin marketplace](#from-a-plugin-marketplace). A draft that was not validated can
    still be imported: the Metadata Builder will show its errors.

## What to provide

- Project documentation, e.g. project design documents, monitoring or operations reports, or methods
  descriptions (PDF or text)
- Data files (CSV or XLSX): one dataset per file, one variable per data column
- OAPMetadata XML, if you have already submitted to OCADS

Tell the AI tool:

- whether the project is new or already exists in the Metadata Builder
- the project ID, and an ID for each experiment. If you have none yet,
  [make them up](projects-experiments/index.md#projects) following the protocol's convention
- what each experiment and dataset is, in a few words, and which experiment each dataset belongs to
- which of your files are for the project, and which for each experiment and dataset

## Installing the skill

### With the quick start prompt

Paste this into Claude or ChatGPT, and it will walk you through the setup that fits you:

> Help me set up the oae-metadata skill so that we can draft metadata files together that follow
> the OAE Data Protocol. See https://schema.oaedata.org/skill/install.md

### Manually, from a zip file

Download [oae-metadata.zip](https://schema.oaedata.org/oae-metadata.zip) and upload it in your AI
tool's skills settings. In Claude (in the browser or the desktop app), open Customize, then Skills.
In ChatGPT, open the skills page in your settings. From then on you can attach your files to any
chat and ask for a draft of OAE metadata from them.

In Claude you can also ask for the plugin file in a chat: "Download
https://schema.oaedata.org/oae-metadata.plugin and offer it to me to install", then press Install.

Saved skills depend on your plan and on code execution being turned on.

### From a plugin marketplace

The protocol's GitHub repository is a plugin marketplace for coding tools that work directly on the
files in a folder on your computer.

In [Claude Code](https://code.claude.com/docs), run these two commands in a session:

```
/plugin marketplace add submarine-mrv/oae-data-protocol
/plugin install oae-metadata@oae-data
```

To receive new versions automatically, type `/plugin`, choose Marketplaces, then `oae-data`, then
Enable auto-update. To update manually, run `claude plugin update oae-metadata@oae-data` in a
terminal.

In [Codex](https://developers.openai.com/codex), run these two commands in a terminal:

```
codex plugin marketplace add submarine-mrv/oae-data-protocol
codex plugin add oae-metadata@oae-data
```

## Staying up to date with the protocol

The skill checks for a newer version of the schema each time it is used. If your copy is out of
date, your AI tool tells you and asks you to install the skill again. The Metadata Builder also
validates every draft against the current schema when you import it.

## Limitations

- An AI-drafted metadata file is a starting point. Review every value against its source before you
  publish.
- Maps and figures are not read. Locations that are only shown on a map are reported as missing.

## For developers

Every page of this site is also published as markdown for AI tools: add `.md` to a page's address
(for example [`/FieldDataset.md`](https://schema.oaedata.org/FieldDataset.md)), or start from
[`/llms.txt`](https://schema.oaedata.org/llms.txt). The skill's own instructions are at
[`/skill/SKILL.md`](https://schema.oaedata.org/skill/SKILL.md); an AI tool that can open web pages
can follow them from there without installing anything. The source of the skill is in the
[protocol repository](https://github.com/submarine-mrv/oae-data-protocol/tree/main/skills).
