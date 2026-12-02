# Contributing

Thanks for helping improve OpenNomos growth Skills.

## What belongs here

- Improvements to `skills/opennomos-playbook` judgment, quality bar, and output shape
- Improvements to `skills/opennomos` connection and verification guidance
- Example Playbooks that teach format (label them as illustrative)
- Docs that make the Skills easier to install and use

## What does not belong here

- Secrets, API keys, private project memory, or customer data
- Full case-library dumps or private indexes
- Local MCP / browser / crawler implementations that duplicate the hosted service
- Claims that cloning this repo self-hosts the entire OpenNomos platform

## How to contribute

1. Open an issue first for large changes to Skill structure or output contracts.
2. Keep Skill bodies readable by agents: clear triggers in frontmatter, concrete steps, honest failure modes.
   Keep `skills/opennomos-playbook/SKILL.md` short; put detail in `skills/opennomos-playbook/references/` and link it from `SKILL.md` with a relative path.
3. Prefer evidence-backed guidance over generic marketing advice.
4. Run `python3 scripts/validate_repo.py` before opening a pull request.
5. For example Playbooks, mark every invented product detail as example data.

## Source of truth

Git is the intended source for public Skill text in this repository. Hosted Skill URLs may lag or stay in sync depending on release process; do not assume automatic production sync unless docs say it is deployed.
