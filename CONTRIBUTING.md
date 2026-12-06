# Contributing

Skills here are treated like code: every change is reviewed and tested before it merges.

## Making a change

1. Create a branch from `main`.
2. Make the change. If it alters what a skill produces, update its golden example and add or update a test case in `evals/`.
3. Run the checks locally:
   ```bash
   python3 scripts/validate_skills.py
   python3 -m unittest discover -s tests -v
   ```
4. Add an entry to `CHANGELOG.md`.
5. Open a pull request describing what changed in the skill's behavior and why.

## Writing skill content

- Keep `SKILL.md` under 500 lines; move detail into `references/` and point to it from the step that needs it.
- The `description` decides when the skill is used. Say what the skill does and list the situations that should trigger it.
- Explain why a rule matters, not just what it is; the model applies reasons better than bare commands.
- Keep golden examples fictional. Never commit customer names, internal ticket numbers, code or screenshots from real products.

## Adding a skill

Create `skills/<skill-name>/SKILL.md` with `name` matching the folder. CI validates every folder under `skills/`.
