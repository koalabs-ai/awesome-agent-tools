# Contribution guide

There are two ways to propose a project. Both end in the same review.

- **With a form:** [propose a project](../../issues/new?template=1-propose.yml). You need a GitHub account and about two minutes.
- **With a pull request:** faster for us, because the checks run by themselves.

## What fits

A project can be on the list when all of this is true:

1. It is useful to somebody who uses or builds AI agents: an MCP server, a skill, a coding agent, a framework, or a tool around them.
2. Its code is in a public GitHub repository with an open licence that GitHub recognises.
3. The repository is at least 30 days old and changed in the last 180 days.
4. Its README says what it does and how to install it.
5. It is not on the list, and it is not a copy of a project that is.

There is no minimum of stars. A paid service can be listed only for the open-source part, and the description says when an account or a licence is needed.

What we do not take: closed projects, lists of other projects, tools for sexual content, spam, breaking into systems without permission or getting around a captcha, and projects whose main purpose is to sell a token.

## Add a project with a pull request

1. Open [`data/list.json`](data/list.json) and add your project in its section, in alphabetical order:

   ```json
   {
     "name": "Example",
     "url": "https://github.com/owner/example",
     "section": "browser",
     "description": "Opens a page and returns its text."
   }
   ```

2. Write the description yourself: what it does, in 20 to 120 characters, with a capital letter at the start and a period at the end. No praise ("best", "powerful") and no links.
3. Run `python3 scripts/build.py`. It writes the list in `README.md`; do not edit that part by hand.
4. Run `python3 scripts/validate.py`. You need Python 3.11 or newer and nothing else.
5. Open the pull request with the title `Add Example`. One project in each pull request.

If you propose your own project, say so in the pull request. It does not count against you.

## What happens next

- A check looks at the file, and asks GitHub for the licence, the age and the last change of every project.
- A person reads the project's README and decides. We aim to answer within 7 days.
- If the answer is no, we say which rule decided it. You can propose it again when that changes.
- Accepted projects are also proposed to the [BotMarket](https://botmarket.bot) catalog, which has its own [checks](https://botmarket.bot/method). To propose something only there, use [its form](https://botmarket.bot/submit).

## Correct or remove an entry

Use the forms to [correct](../../issues/new?template=2-correct.yml) or [remove](../../issues/new?template=3-remove.yml) an entry. If the project is yours and you want it out, we remove it; you do not have to give a reason.

A check runs every week. A project that was archived, that moved, or that had no change in 180 days is corrected or leaves the list.

## Licence of what you send

The list has the [Apache 2.0](LICENSE) licence. By sending a change you agree to publish it under that licence. The projects on the list keep their own licences.
