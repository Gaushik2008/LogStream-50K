# LogStream-50K

Virtualized terminal for simulated streaming logs.

[Official challenge brief](https://geekhaven-scriptwars-2026.vercel.app/tasks/logstream-50k)

## Working application

**[Open live demo](https://logstream-50k-psi.vercel.app)**

![LogStream-50K real Chromium screenshot](screenshot.jpg)

[Passing browser and engine verification run](https://github.com/Gaushik2008/LogStream-50K/actions/runs/50660451182).

## Run locally
Open an HTTP server in the repository:
```sh
python3 -m http.server 8000
```
Visit http://localhost:8000. All application code is vanilla HTML, CSS and JavaScript; no runtime dependencies.

## Features and implementation
- 50,000 initial synthetic records; 5 new records every 200 ms (25/sec).
- Permanent 60-node pool, fixed 30 px height, rAF rendering and full-height spacer.
- Live level filter, literal keyword search with match counts and highlighting, next/previous match, pause/resume, sticky scrolling, jump latest and error-rate sparkline.
- Bounded retention: at most 100,000 logs; once full, evict oldest records in 1,000-record chunks to amortize expensive index rebuilds. The visible anchor and exact intra-row offset are preserved where possible.

### Technical answers
1. `Engine.range()` returns a visible slice bounded by CAP=60. `render()` reuses the same 60 .log-row nodes and translates them to the start offset; it never creates another row. Unused nodes are hidden. The viewport height is capped to maintain the visible coverage even with normal zoom.
2. `scrollTo()` records the actual assigned scroll position as a programmatic marker; the scroll handler distinguishes that from upward user scrolling (wheel also immediately unpins). A filtered index list stores matching positions in the filtered array. Next/previous jump uses index × 30 pixels, independent of the original raw record index.

### Limitations
The public brief mentions a supplied generator but exposes no downloadable starter in the retrieved brief. `generator.js` is an independent synthetic replacement; obtain the official file if organizers require exact generator compatibility. Stream rates are timer-based, and real-browser performance/zoom must be measured before submission. No production service is connected.

## Challenge acceptance evidence

| Area | Implementation |
|---|---|
| Stream | 50,000 initial records; nominal 25 records/sec |
| Virtualization | Fixed pool of exactly 60 log rows; fixed-size spacer math |
| Navigation | Sticky latest, upward unpin, next/previous search |
| Filtering | Severity, keyword matches and highlights |
| Optional story | Live error-rate sparkline; measured render duration |

The passing verification run covers engine regressions, simulated DOM interactions, actual Chromium smoke tests and 390px layout overflow checks. See Limitations for remaining edge cases.

## Tests
```sh
node --check engine.js
node --check app.js
node test.js
```
Expanded engine tests, simulated DOM integration and real Chromium smoke checks passed on GitHub Actions. Browser smoke exercised the primary workflow, checked JavaScript console/page errors, and checked horizontal overflow at 390px. This is targeted verification, not proof of every possible browser/device combination.

## Judge demo (60 seconds)
Watch the received count advance from 50,000, inspect the 60 allocated rows, click Find database errors, then navigate matches. Scroll upward, pause/resume the stream, and jump back to latest. Observe the measured per-render time, not an advertised FPS.

## Verified regression coverage
4,352 scroll ranges, 1,031 binary search and retention anchor positions, 30,000 stream batches under bounded retention, simulated DOM 60-node cap and matching workflow.

Run the optional DOM integration smoke test with Node.js and jsdom installed in the testing environment: `node dom_smoke.cjs`. This dependency is used only for tests, never by the application.

## Deployment
Import this repository into Vercel. Select **Other**, leave build command empty and serve the repository root. No environment variables. Alternatively deploy as any static HTTPS site. Current production URL: [https://logstream-50k-psi.vercel.app](https://logstream-50k-psi.vercel.app). Open it and verify the user stories after each deployment.

## Submission status
Source implementation, local tests, Chromium CI and screenshot evidence completed. Public Vercel application opened successfully in Chromium on 20 December 2026. Live page availability was verified; the detailed browser acceptance suite ran against the candidate source, not every production interaction. Verify organizer AI-assistance/disclosure rules before submitting. Implementation was AI-assisted.

Optional browser smoke script: install Playwright for Python and Chromium in your test environment (not application dependencies), start the local server, and run `python browser_smoke.py`. It captures a screenshot after interaction checks. The script passed in GitHub Actions; local execution requires a supported Chromium installation.

## Quality sprint changes

Search highlights every literal occurrence; navigation uses the actual filtered row indices, and filter/search updates preserve the visible anchor when not following latest. Added literal metacharacter search and multi-match regression checks.

New browser regression checks are included in the verification workflow. Test results for these changes should be confirmed against the associated commit before submission.
