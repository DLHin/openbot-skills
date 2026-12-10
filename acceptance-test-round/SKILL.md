---
name: acceptance-test-round
description: After a batch of changes goes live, walk the user through an acceptance test round. Confirm the changes are really live, prepare separate test data and the needed permissions for each feature, write a step-by-step acceptance sheet (role, action, expected result), collect pass or fail, then sort the bugs, small tweaks and new requests found during testing and hand them to development. Use when the user asks "what should I test or accept", wants a test case, or after a batch of issues is done.
example-prompt: These issues are done. What do I need to test and accept? Set up test cases and walk me through them step by step.
---

# Acceptance test round

Goal: the user never has to guess and can accept by following the sheet; every finding has an owner; the user decides what happens to the test data.

## 1. Confirm the changes are really live
- List the changes in this batch (issues or PRs). Check that each one is merged and that the production deployment succeeded.
- Confirm each new feature is in production with the most reliable evidence, such as deployment records or the production files or pages. "Merged" alone is not proof.
- If a part depends on other unfinished work, write "cannot test this round" with the reason, and leave it out of the sheet.

## 2. Decide what to test
- Write from the user's point of view, not technical detail: each item says what change the user will see.
- One test per feature. Each test uses its own test data, does not depend on other tests, and can run in any order.
- If a button or feature only shows on certain screens, say which screen and which kind of record shows it (users often look on the wrong screen).

## 3. Prepare the test conditions
- **Test data:** create it with the project's own method (domain functions, test data generators, or steps from the project docs), so the data stops at the step where the user starts testing. Start names with "Test" and state the purpose, so it is easy to spot. Never use or change real customer data.
- **Before writing to production:** do a dry run first (no writes). Write only when it looks right, then check again that the state is correct.
- **Role and permissions:** find out which role each step needs and which role the user has now. If the user must switch roles, explain how, and remind them to switch back afterwards.
- **Safe test values:** state which values can be filled in freely (for example test IDs when an external system is not connected). If a step would touch a real external system, stop and ask the user first.
- **Known quirks:** mention quirks that do not affect the test up front (for example a placeholder image that does not load), so the user does not report them as bugs.
- Never print secrets or connection strings in chat or files.

## 4. Acceptance guide for the user
Fixed format:

1. A summary table: test data ID, name, what is being accepted.
2. **Before you start:** role, values that are safe to fill in, known quirks, things to prepare (for example photos).
3. One table per test:

   | # | Role | Action | Expected result |
   |---|---|---|---|

   - One action per row. "Expected result" must be specific enough to tell right from wrong.
   - Include negative tests (for example, leaving a required field empty should be rejected) and permission boundaries (for example, another role should not see it).
4. **After testing:** switch the role back; ask the user to reply "pass" or "fail" for each test, and for any step that differs, attach a screenshot and state the test and step number.

## 5. Collect results and sort feedback
- Record ✓ or ✗ for each test. Never treat an unanswered test as passed.
- Sort every point the user raises into three groups:

  | Group | Example | Handling |
  |---|---|---|
  | Bug | Result differs from "Expected result" | Find the cause first (screenshot, data, code), then open an issue or fix it |
  | Small tweak | Colour, wording, layout, with a clear request | Write the request and hand it to development, following the project's PR process |
  | New request | New flow, unclear request | Follow the project's process: clarify, write a spec, split into tickets; do not start coding directly |

- Each message to development must stand on its own: current state (file and line number), the user's own words, what to do, what not to do, and the done criteria (for example before and after screenshots, PR number).
- If a change departs from the design guide or an earlier decision, ask for a one-line entry in the project's decision log stating who decided and on which day.
- When replying to the user, lead with the result (passed or handed off), then show the change with a simple sketch, and finally say you will notify them when it is live.

## 6. Wrap up
- Once all tests are answered, summarise: what passed, which follow-ups are still in progress, and who owns them.
- Ask the user with a multiple-choice question whether to delete or keep the test data; never delete production data without consent.
- Notify the user when the follow-ups are live; if needed, start a new acceptance round for them.

## Verify success
- Every item on the sheet is in production.
- Each test's data was checked to stop at the right step.
- Every piece of user feedback is sorted and has an owner or is handled.
- The user decided what happens to the test data.
