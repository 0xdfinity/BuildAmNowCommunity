# BuildAmNow Community Submissions

The record store for member submissions: the platform writes here, the reviewer grades here, and members see the result on the website.

## How it works

1. An admin opens an assignment on the platform (dates, skills, rubric).
2. A member submits on the website: repo link, live link, files, notes.
3. The backend writes the submission here as files under `submissions/`.
4. The reviewer (an AI agent run by BuildAmNow) grades it against the rubric and writes a review under `reviews/`.
5. The platform shows the verdict and the feedback to the member. `pass` updates their portfolio and resume.

Members never use GitHub. No issues, no forks, no pull requests. This repo is a machine-run archive.

## Layout

```
catalog/assignments.json    what exists, when it opens and closes, which skills it grants
rubrics/<assignment>.md     how each submission is graded
submissions/<cohort>/<member>/<assignment>/submission.json
reviews/<cohort>/<member>/<assignment>.json
scripts/validate.py         checks every record before it is accepted
```

## Submission record

```json
{
  "member": "malik-yusuf",
  "memberName": "Malik Yusuf",
  "cohort": "2026-cohort-1",
  "assignment": "a1-brand-kit",
  "submittedAt": "2026-12-08T10:00:00Z",
  "repoUrl": "https://github.com/example/work",
  "liveUrl": "https://example.com",
  "notes": "What I built and what I am proud of.",
  "files": []
}
```

## Review record

```json
{
  "member": "malik-yusuf",
  "cohort": "2026-cohort-1",
  "assignment": "a1-brand-kit",
  "reviewedAt": "2026-12-08T12:00:00Z",
  "reviewer": "BuildAmNow reviewer",
  "verdict": "pass",
  "score": 82,
  "feedback": "What worked, what to fix, what comes next.",
  "skillsVerified": ["Brand strategy"]
}
```

`verdict` is one of `pass`, `redo`, or `fail`. `redo` means the member can fix it and submit again.

## For admins

- Add an assignment to `catalog/assignments.json` with `opensAt` / `closesAt` (`null` means always open), the skills it grants, and its rubric path.
- Write the rubric in `rubrics/`. The reviewer follows it exactly.
- Every push runs `scripts/validate.py`. A red check means a record is malformed and will not reach the member.

## License

Internal. All rights reserved.
