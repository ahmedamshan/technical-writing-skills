# DITA authoring rules

Default rules for topics this skill writes. A team's own style guide overrides any of them; if one is provided, follow it and note any conflict with these rules in the review package.

## Contents

1. Topic types
2. Short descriptions
3. Tasks
4. References
5. Markup
6. Writing for AI retrieval
7. Style defaults
8. Maps and reuse

## 1. Topic types

One topic, one purpose.

| Type | Use for | Root element |
| --- | --- | --- |
| Concept | What something is, why it matters, how it behaves | `<concept>` |
| Task | One user goal, done in numbered steps | `<task>` |
| Reference | Settings, fields, parameters, limits, error codes | `<reference>` |
| Troubleshooting | A symptom, its cause and the fix | `<troubleshooting>` |

If a task starts explaining, move the explanation to a concept and link to it. If a concept starts listing every field, move the list to a reference.

## 2. Short descriptions

The short description is often the only text search results, link previews and AI answers show. Write it to stand alone.

- One or two sentences, roughly 50 to 250 characters.
- Say what the user can do or learn, and why it matters.
- Don't repeat the title, and don't start with "This topic".
- Tasks: start with what the user achieves ("Require a reason whenever stock is placed on hold, so...").

## 3. Tasks

- Title starts with a verb in imperative form: "Define hold reasons", not "Defining hold reasons" (unless the house style uses gerunds; match it).
- `<prereq>` for permissions, settings that must be on, and data that must exist.
- `<context>` only if the user needs a sentence of why before starting.
- One `<cmd>` per `<step>`, with one action. Supporting detail goes in `<info>`; the effect of the step goes in `<stepresult>`.
- Use `<choices>` for alternatives within a step, and `<substeps>` sparingly.
- End with `<result>` describing what the user now sees or can do.
- Put conditions before actions: "If the order is a rush order, select...".

## 4. References

- Use `<properties>` or `<simpletable>` for settings and fields: name, description, default, values.
- Give exact defaults and limits only when `verified`.
- Alphabetical or UI order: match how users scan (UI order for a settings page).

## 5. Markup

| Content | Element |
| --- | --- |
| Buttons, menus, fields, tabs | `<uicontrol>` |
| Menu paths | `<menucascade>` with `<uicontrol>` children |
| Window and page titles | `<wintitle>` |
| Text the user types | `<userinput>` |
| System output, messages | `<systemoutput>` or `<msgph>` |
| File names, paths | `<filepath>` |
| API names, parameters | `<apiname>`, `<parmname>`, `<codeph>` |
| Product names that may change | `<keyword keyref="...">` or `<ph keyref="...">` |
| Questions for reviewers | `<draft-comment>` |

Never use `<b>` or `<i>` for semantic meaning. Bold UI labels become `<uicontrol>`.

IDs: lowercase, hyphenated, matching the file name (`define-hold-reasons.dita` has `id="define-hold-reasons"`).

## 6. Writing for AI retrieval

Topics are increasingly read in pieces by search and AI assistants, so each must make sense alone.

- Name the feature and product area explicitly in each topic; don't rely on the parent topic for context.
- No "see above", "as described earlier" or "the following section".
- Put the answer first: the most likely question about the topic should be answered in the short description or first paragraph.
- Use the same term for the same thing everywhere. Synonyms make retrieval and answers inconsistent.
- Fill metadata the team uses (`audience`, `product`, `platform`, `props`) so answers can be filtered by role and version.

## 7. Style defaults

- "Select" for clicking, tapping and checking; "Go to" for navigation; "Enter" for typing; "Press" for keys.
- No Latin abbreviations: "for example", not "e.g."; "that is", not "i.e."; avoid "etc."
- No "please", "simply", "just" or "easy".
- Present tense, active voice, second person.
- Sentence-case titles.
- Spell out acronyms on first use unless the audience uses them daily.

## 8. Maps and reuse

- Propose where new topics go in the map; give a `<topicref>` snippet or a separate small `.ditamap`.
- Reuse with `conref`/`conkeyref` only for content that must stay identical (warnings, shared prerequisites). Don't reuse sentences that only look alike.
- Product and UI names that may change belong in keys.
