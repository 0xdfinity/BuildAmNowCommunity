# BuildAmNow Community Submissions

Assignment and project submissions from BuildAmNow members, checked by a bot and reviewed by a mentor before they count.

## How it works

1. You open an issue with the assignment form.
2. You paste your repo link, your live link, and a line about what you built.
3. A GitHub Action checks the links and labels the issue.
4. A mentor reads it and labels it `passed` or `failed`.
5. Passed work is recorded in `records/` and feeds your portfolio and resume.

## For members

- [Submit an assignment](../../issues/new?template=assignment.yml)
- [Submit a project](../../issues/new?template=project.yml)

Rules: send your own work, keep the links public, one issue per submission. If a link breaks, edit the issue and the bot re-checks it.

## For mentors

- Open the `needs-review` issues.
- Read the work, leave a comment with feedback.
- Add `passed` to approve, or `failed` to send it back.

Approving writes a record file to `records/<member>/<assignment>.json`.

## For admins

- Assignments live in `catalog/assignments.json`: title, `opensAt`, `closesAt`.
- The dropdown in `.github/ISSUE_TEMPLATE/assignment.yml` must use the same ids.
- Leave `opensAt` or `closesAt` as `null` to keep the window always open.
- Labels used by the workflows: `submission`, `auto-passed`, `needs-review`, `late`, `passed`, `failed`.

## Structure

```
.github/
  ISSUE_TEMPLATE/       assignment and project forms
  workflows/            link checks and pass records
catalog/assignments.json  the assignment list and their windows
records/                one JSON record per passed submission
```

## License

Internal. All rights reserved.
