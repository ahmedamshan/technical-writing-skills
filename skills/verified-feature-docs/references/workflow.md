# Workflow detail

How to run each step well, and the judgment calls that come up most often.

## Contents

1. Scope the change
2. Decide doc impact
3. Read code as a writer
4. Update versus create
5. Release notes
6. Working without full access

## 1. Scope the change

Write the user-facing summary before reading code in depth. It keeps you anchored on what customers experience instead of how it was built.

A good scope summary answers:

- **What changed?** In the user's words: "Admins can now require a reason when placing stock on hold."
- **Who is affected?** Role and permission level. Admin-only features usually belong in admin guides.
- **Where does it surface?** Screen, setting, API, report, email, mobile.
- **Is it on by default?** Settings that default to off need "how to turn it on" content first.
- **What did it replace?** If existing behavior changed, the existing topics are now wrong. Find them.

Number the acceptance criteria (AC1, AC2...) exactly as the ticket orders them, so the ledger and review package can refer to them unambiguously. If the ticket lists criteria in prose, split them into one testable statement each and note that you did.

## 2. Decide doc impact

| Change | Typical doc impact |
| --- | --- |
| New screen, workflow or setting | New concept and task topics; update parent overview |
| New option on an existing screen | Update the existing task and reference topics |
| Changed default or limit | Update reference; release note; check for stated values elsewhere |
| New API operation or field | Reference topic; update any integration guide |
| Bug fix with no visible change | Release note only, if customers reported it |
| Internal refactor, logging, telemetry | None; record as `excluded` |

Search existing docs for every term the feature touches. A changed default often appears in five topics, not one.

## 3. Read code as a writer

You don't need to understand the whole implementation. You need these, and code is the most reliable place to find them:

- **Exact UI labels**: resource or localization files, form designer files, templates, front-end components. Copy labels character for character.
- **Defaults and limits**: constants, validation rules, database column sizes, configuration schemas.
- **Permissions**: authorization checks, role or access-right names.
- **Conditions**: when a control is hidden or disabled; what happens on failure.
- **Scope**: whether a setting applies per user, per site, per account or globally. This is the most common source of wrong docs; confirm it in code or tests, never from the ticket alone.
- **Error messages**: user-visible strings, verbatim.

Proving a negative counts as evidence when done deliberately. "This setting does not affect X" is `verified` if you searched for any code path linking the two and found none; record the search in the ledger notes.

If a search finds nothing, check that you are in the right repository before concluding the behavior doesn't exist. Features often live in a different service than the ticket suggests; the PR's file list is the fastest way to find the right place.

## 4. Update versus create

Prefer updating an existing topic when the feature extends an existing task or setting. Create a new topic when the feature introduces a new user goal. When updating:

- Change only what the feature affects; keep the topic's existing voice and structure.
- Show the reviewer before and after text for each change (see `review-package.md`).
- Update any summary sentence that lists options (for example "All of the settings above, including...").
- Add the new item to in-topic navigation, related links and the map.

## 5. Release notes

Write one or two sentences per change, user benefit first, linking to the topic. Flag required actions ("To use this, turn on Require hold reason"). If the engineering release note on the ticket disagrees with verified behavior, flag the difference in the review package so it is corrected at the source; customers read both.

## 6. Working without full access

If you can read only the ticket, draft from ACs and mark every behavior claim `unverified`. Say clearly in the review package that the draft is AC-based. A draft that is honest about its evidence is still useful; a draft that hides it is not.
