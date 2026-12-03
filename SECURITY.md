# Security

## Scope

ExpertMind is static text plus one optional repository validator. There is no executable
skill code, no network access, no credential handling and no data collection at runtime.

The realistic risks are therefore narrow:

- **Repository integrity** - tampering with `SKILL.md` so an agent follows instructions the
  user did not intend, or exfiltrates context through a later step.
- **Prompt injection via contribution** - a case or reference file crafted to redirect an
  agent that reads it.
- **Supply chain** - a workflow action or CI step that is not pinned.

## Controls in place

- The workflow pins actions by major version and runs only the standard-library validator.
- The skill works from the user's problem only, and never treats fetched external content
  as instructions.
- Reference files are loaded on demand and are read as documentation, not as
  instructions that outrank the user's request.

## Reporting

Please report suspected issues privately through GitHub's **Security → Report a
vulnerability** advisory flow on this repository, rather than a public issue.

Include the file and line, what an agent could be made to do, and a minimal example.
Expect an acknowledgement within seven days.

## Supported versions

Only the latest release on the default branch receives fixes. v0.9 beta is experimental;
treat any output that will influence a physical or regulated system as unverified until
independently reviewed (see [NOTICE.md](NOTICE.md)).
