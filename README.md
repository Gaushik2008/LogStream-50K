# LogStream-50K

Virtualized terminal for simulated streaming logs.

[Official challenge brief](https://geekhaven-scriptwars-2026.vercel.app/tasks/logstream-50k)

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
- Bounded retention: latest 100,000 logs retained; oldest records evicted.

### Technical answers
1. `Engine.range()` returns a visible slice bounded by CAP=60. `render()` reuses the same 60 .log-row nodes and translates them to the start offset; it never creates another row. Unused nodes are hidden. The viewport height is capped to maintain the visible coverage even with normal zoom.
2. `scrollTo()` records the actual assigned scroll position as a programmatic marker; the scroll handler distinguishes that from upward user scrolling (wheel also immediately unpins). A filtered index list stores matching positions in the filtered array. Next/previous jump uses index × 30 pixels, independent of the original raw record index.

### Limitations
The public brief mentions a supplied generator but exposes no downloadable starter in the retrieved brief. `generator.js` is an independent synthetic replacement; obtain the official file if organizers require exact generator compatibility. Stream rates are timer-based, and real-browser performance/zoom must be measured before submission. No production service is connected.

## Tests
```sh
node --check engine.js
node --check app.js
node test.js
```
Expanded engine tests and simulated DOM integration smoke checks passed in the development environment. A real Chromium executable was unavailable locally; physical pointer workflows, visual layout, browser console, and deployed behavior are not certified. DOM smoke checks use a simulated DOM, not a browser.

## Judge demo (60 seconds)
Watch the received count advance from 50,000, inspect the 60 allocated rows, click Find database errors, then navigate matches. Scroll upward, pause/resume the stream, and jump back to latest. Observe the measured per-render time, not an advertised FPS.

## Verified regression coverage
4,352 scroll ranges, 1,031 binary search and retention anchor positions, simulated DOM 60-node cap and matching workflow.

Run the optional DOM integration smoke test with Node.js and jsdom installed in the testing environment: `node dom_smoke.cjs`. This dependency is used only for tests, never by the application.

## Deployment
Import this repository into Vercel. Select **Other**, leave build command empty and serve the repository root. No environment variables. Alternatively deploy as any static HTTPS site. Open the deployed URL and manually verify the user stories; add a real screenshot or short recording and the deployed URL to this README.

## Submission status
Source implementation and local tests completed. Live deployment URL and actual screenshots are pending; no claim of final judging readiness. Verify organizer AI-assistance/disclosure rules before submitting. Implementation was AI-assisted.

Optional browser smoke script: install Playwright for Python and Chromium in your test environment (not application dependencies), start the local server, and run `python browser_smoke.py`. It captures a screenshot after interaction checks. This script is supplied but has not run successfully here because Chromium is missing.
