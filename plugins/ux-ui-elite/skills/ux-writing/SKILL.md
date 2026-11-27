---
name: ux-writing
description: >-
  Write and fix interface copy: headlines that make a checkable claim, button labels that
  name the outcome, form labels and hints, error, empty, loading and success messages,
  onboarding, notifications, confirmation dialogs, pricing and plan copy, with a ban list of
  AI-slop phrases and a voice chart from the brief. Use when the user asks "write the copy",
  "improve the microcopy", "rewrite this error message", "what should the button say",
  "the headline is weak", "make the copy less generic", or a project reaches gate G6. Not for
  long-form blog or SEO writing.
argument-hint: "[screen, copy deck or project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# UX writing: the words are the interface

People read about a quarter of the words on a page, so the words they do read must carry the job. Elite products use specific, verb-led, sentence-case copy in the product's own vocabulary with real numbers. AI and template copy says "Unlock your potential", "Seamless", "Get started", and three one-word sentences with full stops.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` (writing rules and the banned word list) and the brief (tone pairs, user, job).
2. Read `references/copy-patterns.md`: patterns and examples for every message type.
3. Collect the facts the copy needs: real product features, real numbers with sources, real prices, real customer names with permission. Missing proof is `[NEEDS PROOF]`, never invented.

## Method

1. **Voice chart.** From the three tone pairs, write a small chart: for each pair, what it sounds like, what it never sounds like, and one example line. Save in `system/voice.md`.
2. **Headline test.** A headline names who it is for and what changes for them, in the user's words, with a specific noun or number. Test: could a rival put the same line on their site? If yes, rewrite.
3. **Buttons and links.** Verb plus object ("Create invoice", "Book a table for 4"). First person or "my" when it is about the user's own thing ("Start my trial"). Low-commitment verbs early in a journey ("See plans" before "Buy"). The label matches what happens next. Never "Submit", "Click here", "Learn more" alone (say more about what).
4. **Forms.** Labels are nouns the user recognises ("Work email"). Hints explain format or why we ask. Errors say what happened and how to fix it, in plain words, without blame: "Enter a date in the future" not "Invalid input".
5. **States.** Empty states: what goes here, why it is empty, one action. Loading: say what is happening when it takes more than 2 s ("Importing 1,240 contacts"). Success: confirm the outcome and the next step. Failure: what failed, whether data is safe, what to do.
6. **Reassurance at the point of doubt.** Answer the main objection right where it arises: next to the price, under the payment button, beside the trial start ("We will remind you 3 days before you are charged").
7. **Confirmations.** Name the action and the object. The destructive button repeats the verb ("Delete project"), the other says "Keep project" or "Cancel". No confirmshaming ("No thanks, I like paying more").
8. **Microcopy craft.** Sentence case. Numbers as digits. Specific times and dates. Front-load the key word in links and headings. Cut every word that does not change meaning. Curly quotes and a real ellipsis.
9. **Lint.** Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" <copy files or build folder>`. Fix every slop-copy, em-dash-copy, triad-slogan, fake-stats and fake-people finding.

## Gate (part of G6)

- `system/voice.md` exists.
- Every screen's copy is real, with no lorem ipsum and no placeholder people or logos.
- slop_scan copy rules all pass.
- Every number and quote has a source or a `[NEEDS PROOF]` marker.

## Acceptance tests

- `grep -riE "submit|click here|lorem" build/` returns nothing user-facing.
- Each error message has a cause and a fix (spot check five).
- The headline swap test passes against the three rivals.

## Common mistakes

- Clever over clear. Puns in navigation and buttons.
- Title Case On Every Label.
- Marketing claims inside the product ("Our powerful dashboard").
- Apologising in every error ("Oops! Something went wrong").
- Writing copy after the design is final. Copy changes layout. Write it with the wireframes.

## Output

- `system/voice.md`, `ux/copy-deck.md` (all strings by screen), and the copy in the build.

## References

- `references/copy-patterns.md`: patterns and before and after examples for headlines, buttons, forms, errors, empty, loading, success, onboarding, pricing, notifications, dialogs.
