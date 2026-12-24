# junior-dev-cv

An agent skill that helps junior software engineers write an honest, ATS-friendly CV. It defaults to **Egyptian market conventions** and can switch to Gulf or US/EU conventions.

## What it does

- Interviews you for real facts first instead of guessing
- Never invents metrics, certificates, or titles; unconfirmed numbers are tagged `[VERIFY]`
- Chooses section order based on your background (graduate, production experience, self-taught)
- Applies region-specific rules, and asks you about the uncertain ones (photo, military status, personal details)
- Checks that every listed skill is backed by a bullet
- Produces a matching Wuzzuf / LinkedIn profile checklist for Egypt

## Layout

```
junior-dev-cv/
├── SKILL.md                    # workflow and core rules
├── LICENSE
├── scripts/
│   └── check_cv.py             # optional offline checker (stdlib only, read-only)
└── references/
    ├── guidelines.md           # profiles, bullets, template, checklist
    └── regions/
        ├── egypt.md            # default
        ├── gulf.md
        └── global.md           # US / UK / EU
```

## Use it

- **Claude:** place the `junior-dev-cv` folder where your Claude skills live (or upload it as a skill) and ask for a CV.
- **Other agents:** most accept instructions as Markdown. Paste `SKILL.md` as the instructions and attach the `references/` files as context, or point the agent at the folder.

## The checker script

`scripts/check_cv.py` is optional. Agents that can run Python use it; others follow the manual checklist. It uses only the Python standard library, makes no network calls, and only reads the file you give it.

```
python3 scripts/check_cv.py cv.md
```

It reports errors (skills not backed by bullets, leftover `[VERIFY]` tags, unfilled placeholders), warnings (filler phrases, weak openers, too many or too long bullets, missing email or phone, and AI-polish tells like consecutive colon-headline bullets, contrast crutches, dense semicolons, buzzwords, or repeated bullet openings), and a list of every number in the CV for you to confirm. Exit code is 1 if there are errors.

It checks structure, not truth: it cannot tell whether a number is real. That is still your job.

## How reliable are the regional rules?

Each rule in `references/regions/` is labeled sourced, mixed, unverified, or judgment. Evidence on Egyptian tech hiring is thin, so several items are open questions rather than facts. See the "Research gaps" section of `egypt.md`. Pull requests with real recruiter evidence are welcome.

## License

MIT — see [LICENSE](LICENSE).
