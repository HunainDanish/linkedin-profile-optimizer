---
name: linkedin-profile-optimizer
description: Rewrite a LinkedIn profile so recruiters and clients find it and reply - headline, About, experience bullets, skills order and featured section - then write a week of posts in the user's own voice. Checks every LinkedIn character limit. Use when the user shares a LinkedIn profile, CV or bio and wants more profile views, recruiter messages, clients or followers, or asks for LinkedIn posts.
---

# LinkedIn profile optimizer & post writer

Turn a profile into one that shows up in recruiter search and makes the right reader message the user.
Everything is written in the user's voice, from facts they gave you. **Never invent jobs, numbers,
clients, degrees or skills.** If a strong claim needs a number you do not have, ask for it or leave a
`[add number]` marker.

## 1. Gather

Ask for (or read from files / pasted text): current headline, About, experience entries, skills list,
education, and **the goal** - one of: get hired (which role, which country), win freelance clients (which
service, which buyers), or grow an audience (which topic). One goal per profile; it decides every word.

If the user cannot paste the profile, ask them to use LinkedIn's *More → Save to PDF* and share the PDF.

## 2. Diagnose (show this first, short)

Score each part 0-2 and say the single biggest problem in one line each:

| Part | What good looks like |
|---|---|
| Headline | role + niche + proof or outcome; the search keywords recruiters type |
| About | first 2 lines (≈ 300 chars shown before "see more") hook the target reader |
| Experience | bullets start with a verb and end with a result; numbers where true |
| Skills | top 3 pinned skills = the exact keywords of the goal role |
| Featured | 1-3 proofs: project, case study, portfolio, article |
| Photo/banner | banner says what you do and for whom (suggest text, the user makes it) |

## 3. Rewrite

- **Headline** (≤ 220 chars): `Role | Niche keywords | Proof/outcome | Who you help`. Give 3 options:
  search-heavy, outcome-heavy, and personality-heavy. Recommend one for the goal.
- **About** (≤ 2,600 chars): hook line for the target reader → what you do and for whom → 3 proof points
  with numbers → how you work / stack → clear call to action (DM, email, link). Short paragraphs, no
  buzzword soup ("passionate", "results-driven", "synergy").
- **Experience bullets**: 3-5 per role, `Verb + what + how + result`. Keep each under ~200 chars.
- **Skills**: list the 3 to pin first, then up to 50 total, ordered by the goal's keywords.
- **Featured**: what to pin and the one-line caption for each.
- **Open to work / services**: which titles and locations to set.

Run `python scripts/check_limits.py profile.json` (fields: headline, about, experience[], posts[]) to
confirm every field fits LinkedIn's limits before handing it over.

## 4. Posts (a week, if asked)

Write 5 posts the user can actually stand behind, each a different format:
1. Story: a real problem they solved, what they learned.
2. How-to: 5 steps or a mini checklist from their field.
3. Opinion: one contrarian but defensible take.
4. Proof: a project result with a screenshot suggestion.
5. Question: invites comments from the target audience.

Rules: first line ≤ 140 chars and makes people click "see more"; short lines with white space; no more than
3 hashtags at the end; no engagement bait ("comment YES"); ≤ 3,000 chars. Suggest the best posting time
for the audience's time zone.

## 5. Hand over

Paste everything in the order the user edits LinkedIn (headline → About → experience → skills → featured)
so they can copy field by field, and save it to `linkedin-rewrite.md`. Do not log in or edit LinkedIn for
the user unless they explicitly ask and are signed in themselves.
