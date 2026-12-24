# Junior Developer CV Guidelines

## 1. Section order by profile

Always start with the header (name and contact), then:

| Profile | Order |
|---|---|
| A. CS / engineering graduate | Technical Skills, Education, Projects, Work Experience |
| B. Production experience (internship, freelance, contract, real client work) | Technical Skills, Work Experience, Projects, Education |
| C. Self-taught / bootcamp / career switcher | Technical Skills, Projects, Work Experience, Education |

Rationale: put the strongest proof of capability first. Production experience beats projects; projects beat coursework. For a mixed background (for example self-taught with real production work), pick B or C by which section is stronger.

Keep company or client work under Work Experience, never under Projects. Label side work clearly (volunteer, freelance, open source) so it is not mistaken for full-time employment.

## 2. Technical Skills

Comma-separated, grouped by category:

- Languages
- Frameworks & Libraries
- Databases & Tools
- Concepts (only ones demonstrated, e.g. REST API design, authentication, testing)

Rule: every skill listed must appear in at least one bullet below. Remove anything that is not backed by evidence.

## 3. Bullets

Pattern (adapted from the Google "XYZ" formula): **Accomplished [X], measured by [Y], by doing [Z].**

In practice: *action verb + what you built or fixed + how (tools, approach) + measurable or concrete result.* A baseline for comparison makes a number meaningful ("from 800 ms to 200 ms").

Guidance:
- One or two lines each; 2-3 bullets per role or project.
- Lead with the verb. Avoid "responsible for" and "worked on".
- Prefer real numbers. If none exist, use concrete facts: "Built 24 REST endpoints with JWT auth and role-based access for a 3-role admin dashboard."
- Show engineering decisions: why this database, pattern, or structure, and what problem it solved.
- Never invent a number. Use `[VERIFY: ...]` for unconfirmed ones.

Weak: "Worked on backend API using Node.js."
Better (no number available): "Designed and built a REST API in Express and TypeScript with MongoDB, covering authentication, role-based permissions, and request validation for a production student-organization board."

## 4. Projects

Format: **Name** | *Stack* | repo link | live link

Each project bullet set should cover: the problem, a key engineering decision, and proof (tests, deployment, usage, or a measured result). Include links the user can actually keep working.

## 5. Summary or headline

Governed by the region file. Egypt default: a 2-line summary is acceptable. US/EU default: usually skip, or one headline line for non-traditional backgrounds. Always specific, no adjectives like "passionate". Example form: "Backend engineer (Node.js / TypeScript, PostgreSQL, MongoDB) building production REST APIs." Offer it; do not force it.

## 6. ATS and formatting notes

- Single column, standard fonts, text-based PDF or DOCX.
- Contact info in the body. Some ATS engines skip page headers and footers.
- Standard headings help parsing. Avoid text inside images, tables, and icon graphics.
- Do not promise "ATS-proof" or "100% parsing". Parsing quality varies by system. Most ATS tools organize and search applications; a human normally makes the decision, so write for a skimming human first.
- Tailor keywords to the job description, but only where the experience is real.

## 7. Template

```markdown
# [Full Name]
[City, Country] | [Phone] | [Email] | [LinkedIn] | [GitHub] | [Portfolio]

[Optional one-line headline]

## TECHNICAL SKILLS
- **Languages:** ...
- **Frameworks & Libraries:** ...
- **Databases & Tools:** ...
- **Concepts:** ...

## PROJECTS
**[Project]** | *[Stack]* | [Repo] | [Live]
- ...
- ...

## WORK EXPERIENCE
**[Title]** | [Company], *[Location or Remote]* | *[Dates]*
- ...
- ...

## EDUCATION
**[Degree]**, [University] | *[Year]*
```

Reorder sections per the profile table.

## 8. Final checklist

- [ ] Every number is real and confirmed by the user, or tagged `[VERIFY]`
- [ ] Every listed skill appears in a bullet
- [ ] Dates, titles, and employers match what the user told you
- [ ] No tutorial-clone projects unless the user can defend real decisions
- [ ] Single column, contact info in body, standard headings
- [ ] No filler adjectives; every bullet shows an action and a result or concrete fact
- [ ] Tailored to the job description, if one was given
- [ ] Notes block lists open questions and removed items

## 9. AI-Polish Tell Checks (Rewrite Before Finalizing)
- **Colon-headline symmetry:** If 2+ bullets in a section start with `Topic: clause`, rewrite at least one into a direct action or outcome statement.
- **Contrast crutches:** Flag `not X, but Y` / `using X, not Y` patterns; keep only where a real architectural boundary needs clarification.
- **Dense semicolon stacks:** Split bullets with 2+ semicolons into separate bullets or trim secondary clauses.
- **Uniform cadence:** Check the first 2–3 words of each bullet in a role; break repetitive parallel templates while keeping facts intact.
