---
name: auto-web-testing
description: Use when validating a web form, admin action, upload flow, or regression path with Chrome for Testing and Playwright, especially when manual clicking is noisy, browser-only bugs are suspected, or repeatable smoke/probe scripts are needed.
---

# Auto Web Testing

## Overview

This skill turns one-off browser clicking into repeatable Web verification with Chrome for Testing and Playwright.
It is most useful when you need a script that can prove what the page did, what requests were sent, and where the flow broke.

## When to Use

Use this skill when:
- A Web flow works inconsistently and manual retesting is slow
- You need to verify forms, uploads, admin actions, or regressions end to end
- You want request/response logs, page text snapshots, and browser console output together
- You already have a local dev server and want a reusable smoke test or probe script

Do not use this skill when:
- The task is pure unit testing with no browser behavior involved
- You only need a one-line DOM check in an existing test suite
- The real blocker is backend setup, auth secrets, or missing seed data

## Quick Reference

- **Smoke test**: Verify the happy path end to end
- **Probe script**: Reproduce one suspicious action and capture evidence
- **Diagnostic dump**: Record page text, console, requests, and dialogs without strong assertions
- **Chrome for Testing**: Use a known local browser binary so results stay stable
- **Debug hook**: A page-exposed helper like `window.__createDebugSubmit` for hard-to-reach UI steps

## Implementation

### 1. Pick the script type first

| Situation | Script type | Goal |
|---|---|---|
| Need fast regression coverage | Smoke test | Prove the golden path still works |
| One action is failing silently | Probe script | Force the action and capture evidence |
| Not sure where it breaks | Diagnostic dump | Observe the whole page without strong assumptions |

### 2. Keep each script small and focused

A good script usually has these parts:
1. Launch Chrome for Testing with Playwright
2. Register listeners for request, response, console, and dialog events
3. Open one page and perform one focused flow
4. Save logs to a text file
5. Assert only the key outcome for that script

### 3. Use consistent log prefixes

Recommended prefixes:
- `REQ` request line
- `REQ_BODY` request body snippet
- `RES` response line
- `RES_BODY` response body snippet
- `CONSOLE` browser console
- `DIALOG` alert/confirm/prompt
- `SNAPSHOT` page text or selected state
- `ASSERT` explicit pass/fail note

### 4. Prefer stable selectors and controlled hooks

Use in this order:
1. Accessible text or role selectors
2. Stable attributes like `data-testid`
3. Page debug hooks exposed on `window`
4. React internals only as a last-resort probe, not as the default pattern

### 5. Separate browser automation from project-specific assumptions

Keep configurable items near the top of the script:
- Base URL
- Password or test input
- Chrome binary path
- Output file path
- Expected success text

## Common Mistakes

| Mistake | Why it hurts | Better approach |
|---|---|---|
| One huge script covering everything | Hard to debug and maintain | Split by flow: create, admin, comment delete |
| Only checking final page text | You miss transport-layer failures | Also log requests, responses, console, dialogs |
| Hard-coding too much business data | Script becomes project-bound | Use top-level config constants |
| Using fragile click chains only | Web UI may swallow events | Add debug hooks for tricky flows |
| Treating probe hacks as normal test style | Future reuse gets messy | Mark probes as diagnostic-only |

## Recommended Repository Layout

```text
auto-web-testing/
├─ SKILL.md
├─ README.md
├─ docs/
│  ├─ script-types.md
│  ├─ output-format.md
│  └─ adapting-to-a-project.md
└─ examples/
   ├─ create-post-smoke-test.py
   ├─ admin-smoke-test.py
   └─ admin-comment-delete-probe.py
```

## Real-World Pattern

A strong Web testing toolkit usually has three layers:
- one smoke test for the main happy path
- one admin/maintenance smoke test
- one or more probes for historically flaky actions

That mix gives fast regression coverage without pretending every failure needs a full end-to-end suite.
