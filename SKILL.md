---
name: junior-dev-cv
description: Write or rework a resume/CV for a junior software engineer (0-2 years of professional experience, including self-taught, bootcamp, and career switchers). Defaults to Egyptian market conventions and can be switched to Gulf or US/EU. Use when the user asks to create, improve, tailor, or review a developer CV. Interviews the user for real facts first and never invents metrics.
---

# Junior Developer CV Skill

Produce a clean, single-column CV that parses correctly in applicant tracking systems and is easy for a recruiter to skim, tuned to the target region. Every claim must be true and defensible in an interview.

## Non-negotiable rule: no invented facts

- Never make up metrics, titles, dates, employers, skills, certificates, language levels, or results.
- If the user has no number for an achievement, do not guess one. Use concrete non-numeric facts instead: scope, stack, users, data size, number of endpoints, what was owned, what problem was solved.
- If a number is plausible but unconfirmed, tag it `[VERIFY: ...]` and tell the user to confirm or delete it before sending.
- Before finishing, list every number in the CV and ask the user to confirm each one is real.

## Region

- **Default region: Egypt.** Read `references/regions/egypt.md`.
- If the user targets another market, or the employer is headquartered abroad, switch: `references/regions/gulf.md` or `references/regions/global.md`. If the user names a region with no file, say so, fall back to `global.md`, and flag what you could not verify.
- Region files label each rule as sourced, mixed, unverified, or judgment. Respect the labels: ask the user about unverified or mixed items (photo, military status, personal details) instead of deciding silently, and never present an unverified item as a firm rule.

## Workflow

1. **Intake.** Ask only for what is missing, in one short batch: full name, contact links, target role and stack, region (assume Egypt if not stated), job description if tailoring, education, work or freelance history, 2-4 best projects with real details (problem, what they built, tools, any measurable result, repo or demo link), language levels.
2. **Region questions.** Ask the region file's "items to ask" (for Egypt: photo, military status for male candidates, personal details, Arabic version).
3. **Pick the profile** and section order from `references/guidelines.md` (CS graduate, production experience, or self-taught / career switcher). For a mixed background, choose the order that puts the strongest proof first and say why in one line.
4. **Tailor.** If a job description is given, mirror its real keywords only where the user has genuine experience. Drop irrelevant items.
5. **Write bullets** with the accomplishment pattern in `references/guidelines.md`.
6. **Skills check.** Every skill listed must appear in at least one bullet. Remove any that do not.
7. **Format** with the template in `references/guidelines.md`, applying the region defaults.
8. **Review pass.** Run the checklist in `references/guidelines.md`. If Python is available, also run `python3 scripts/check_cv.py cv.md` on the draft and fix any errors it reports, then show the CV with open `[VERIFY]` items and questions.
9. **Platform profile (Egypt default).** Offer a matching checklist for the Wuzzuf and LinkedIn profiles, using the same facts.

## Defaults (the user may override any of these)

- Length and summary rules come from the region file. Egypt: 1 page, 2-line summary acceptable.
- Single column. No tables, icons, skill-rating bars, or text boxes. Contact info in the page body, not the page header or footer.
- Standard section names: Technical Skills, Work Experience, Projects, Education.
- 2-3 bullets per role or project, each one or two lines.
- Skip generic tutorial projects unless the user can explain real design decisions in them.

## Naturalness & Anti-AI-Editing Guardrails
- Avoid defaulting to `"Headline: explanation"` colon openers on consecutive bullets.
- Avoid sharp contrast framings (`"X, not Y"`, `"rather than Z"`) unless factually necessary for disambiguation.
- Keep bullets single-focus; avoid chaining multiple semi-independent clauses with semicolons.
- Vary sentence openings and cadence naturally instead of repeating one verb or rhythm across every role.
- Keep metrics grounded and specific (ranges, counts, scope); never invent numbers or add fake typos/regressions to "look human."
- Preserve consistent date formatting, capitalization, and punctuation across the document.

## Output

Deliver the CV in Markdown (or the format the user asks for), then a short notes block: region and profile chosen, `[VERIFY]` items, skills removed for lack of evidence, items the region file marks unverified that you left to the user, and questions that would strengthen weak bullets.
