---
description: Draft today's devlog entry from today's commits, merged PRs, and closed issues
---

Draft a devlog entry for today.

1. Get today's date as `YYYY-MM-DD` (local time).
2. Gather what happened today:
   - Commits: `git log --since=midnight --all --no-merges --format="%h %s"`
   - Merged PRs: `gh pr list --state merged --search "merged:<today>" --json number,title,body`
   - Closed issues: `gh issue list --state closed --search "closed:<today>" --json number,title,body`
3. Write the draft to `docs/devlog/<today>.md`.
   - If `docs/devlog/TEMPLATE.md` exists, follow its structure exactly.
   - Otherwise use these sections: **Shipped**, **Broke**, **Decided**, **Learned**, **Next**.
   - Fill **Shipped** from the merged PRs and closed issues, with links (`#N`).
   - For **Broke**, **Decided**, and **Learned**, use only what the commits, PRs, and issues support. Where they say
     nothing, leave a `TODO:` prompt for the author instead of inventing content.
   - Fill **Next** from open issues in the current milestone (`gh issue list --state open --milestone <name>`), if any.
4. If `docs/devlog/<today>.md` already exists, don't overwrite it: show the draft and ask how to merge it.
5. Don't commit. Tell the user the file path and which sections need their input.
