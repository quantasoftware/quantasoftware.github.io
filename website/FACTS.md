# Facts the website states, and where each comes from

Checked 4 Nov 2026 against: the Electron repo (`~/quanta`, HANDOFF.md at 2.0.0~dev71), the Android repo
(`~/quanta-android`, HANDOFF.md at 0.7.0~dev15.3r.1.10), the project doc `quanta-pdf-status.md`
(25 Oct), and the Android design file **Quanta-v46.html**.

- **✓ source**: confirmed in the code notes (HANDOFF.md) or status doc
- **✓ design**: shown that way in the v46 design (built or planned, the design doesn't always say which)
- **⚠ you**: I couldn't confirm it. Please answer, or tell me to change or remove it.

## Settled (4 Nov)

| Fact | Status |
|---|---|
| Site address `mehedi-hasan29.github.io/quanta/`, repository `github.com/mehedi-hasan29/quanta` | ✓ you (4 Nov): "Quanta", since the site covers the whole family |
| Android comes to **Google Play first** (Android, Download, What's New pages) | ✓ you (4 Nov); Android notes: Release 1 (0.8.0) after a 14-day closed test |
| Bangla pages off for now | ✓ you (4 Nov) |

## Everywhere

| Fact | Status | Note |
|---|---|---|
| Free software, GPL-3.0 | ✓ source | Both repos carry GPL-3.0-or-later |
| "No telemetry, no crash reports, no account" | ⚠ you | Android notes: Glean and Nimbus come in with Android Components, unused, "check in A9/A10 that nothing phones home". Confirm before launch. |
| "Nothing about you leaves your device" | ⚠ you | True for the browser itself. Exciton online and Describe images send the question or picture to Groq (the app says so each time). The site words it "only if you choose", which fits. |
| Quanta PDF, Scan, Exciton built in first, separate apps later | ✓ source | Project notes |

## Quanta for Linux (Electron 2.0)

| Fact | Status | Note |
|---|---|---|
| Idle tabs sleep after 15 min / 1 h / 4 h (default on, 1 h) | ✓ source | dev43 |
| Wake with scroll, history (back/forward) and typed text | ✓ source | dev43 |
| Pinned, playing and active tabs never sleep | ✓ source | dev43 (also: being typed in, devtools open, signing in, camera/mic in use) |
| Pinned tabs; named, coloured tab groups | ✓ source | dev42 |
| Site panel opened by the shield **at the right end** of the address bar (or the lock at its left) | ✓ source | dev44. **Fixed today**: Linux page and Help said "at the start / at the left". |
| Camera, microphone, location (+ notifications, pop-ups) in the panel; change applies at once with Undo | ✓ source | dev44 |
| Pop-ups held back unless you pressed or typed in the page within 5 s; a quiet note | ✓ source | dev44 |
| Follows GNOME fonts, text size and accent live; Quanta's own look in Settings | ✓ source | Settings › Appearance |
| Follows the GNOME **icon theme** | ⚠ you | Notes mention icons in "eight styles" and the system's icons; confirm the icon theme is followed |
| Tested on GNOME/Wayland, Weston, Openbox, plain X | ✓ source | Every build runs all four |
| Make Quanta the default browser from its Settings | ⚠ you | Not found in HANDOFF.md |
| Profile folder `~/.config/quanta` | ✓ source | README |
| Install with `sudo apt install ./quanta*.deb`; remove with `apt remove <package>` | ⚠ you | No .deb packaging in the repo yet. Needs the real file and package name on release day, plus the SHA-256. |
| 64-bit Ubuntu 26.04 LTS or another Debian-based system of the same age | ⚠ you | Matches your laptop; say if older Ubuntu (24.04) should be listed |
| Version shown: "2.0 early preview" | ✓ source | package.json 2.0.0-dev.71 |
| **Drawings:** the 5 desktop scenes show a "12" blocked count on the shield | ⚠ you | Shield isn't on Linux yet (roadmap says Planned). Redraw from Linux screenshots, or I can take the count off now. |
| Exciton on Linux: a panel beside the page, private (Ollama) | ✓ source | Exists behind `QUANTA_EXCITON=1` (Exciton 0.1.0~dev19); site says "In development" |

## Quanta for Android

| Fact | Status | Note |
|---|---|---|
| GeckoView, the engine inside Firefox | ✓ source | Gecko 157, moving to 158 |
| Shield built on uBlock Origin; cookie-notice lists on by default; "hidden, not refused" | ✓ source | A3, A4 |
| Switch Shield off for one site **with Undo** | ⚠ you | v46 shows the switch and "Nothing is blocked while Shield is down", no Undo note. Help page says an Undo note appears. |
| Blocked list by domain (tracker / ad / social tracker) | ✓ design | "Blocked on this page" |
| Up to six live tabs; older tabs rest and reload when opened | ✓ source | Live-tab limit 6 (8 Oct) |
| Open / Private / Groups switcher, tab groups | ✓ design | v40–v44; groups are in the design, not yet in a build per HANDOFF ("no tab groups yet") |
| Light / Dark, Dim or Black, colours, bold icons | ✓ design | Settings › Theme and colour |
| Bars tinted with each site's colour | ✓ source | Site tint (dev5), from the manifest's theme colour |
| Notifications blocked; camera, mic, location ask; videos don't start with sound | ✓ design | Site settings: Notifications Blocked, Autoplay "Muted only" |
| Links: Ask each time / Open in the app / Stay in Quanta; never from private tabs | ✓ source + design | |
| Delete browsing data: Last hour / Today / All time, Undo for a few seconds | ✓ source + design | The time range applies to history only (A5 dev2) |
| Downloads go to the phone's Download folder | ✓ design | |
| Every control labelled, at least 48 dp; TalkBack pass | ✓ source | |
| New tab: real icons, clock, wallpaper or your own photo, Shield count | ⚠ you | Wallpaper and photo ✓ source (0.7.0~dev1); the **clock** wasn't found |
| Exciton: online first with free models; private on the phone later | ✓ design | v46: GPT-OSS 120B / Qwen3.8 27B on Groq, Qwen3 1.7B (1.1 GB) on the phone. Android Exciton is in dev builds. |
| Bangla, the whole app | ✓ source | App languages English and বাংলা planned |

## Quanta PDF

| Fact | Status | Note |
|---|---|---|
| Comes with Quanta for Android | ✓ source | |
| Follows Acrobat for marking and saving | ✓ source | Your rule; deviations named in the status doc |
| Reading mode, viewer colours, dark pages, remembers where you stopped | ✓ design | v25 "done", Settings › Quanta PDF |
| Highlight from the selection, comments, drawing; tap a mark to recolour, note, delete with Undo | ✓ design | |
| Fill and sign, saved signature, autofill from addresses | ✓ design | |
| Organise in place with Undo; combine, split, extract | ✓ design | |
| Make smaller: three levels, every page compared before keeping | ⚠ you | Design shows the progress screens; the "compared" check is from the plan |
| Password with AES-256 | ⚠ you | Design shows Set a password; AES-256 is from the plan |
| Marks save into the PDF where Android allows, else a "name (marked).pdf" copy | ✓ design | Settings › Quanta PDF |
| New PDFs to Download › Quanta PDF, first in Recent | ✓ source + design | |
| Recognise text: English and Bangla, built in, offline | ✓ design | v26 boards "as built". **Changed today** from "Planned, English, Bangla and more" to "In testing, English and Bangla". |
| Password-protected PDFs fully editable: "Next" | ⚠ you | Still next? |
| Edit existing text; Word files: "Planned" | ✓ source | dev15.3s |
| Not on the site yet: the screenshot editor (crop, draw, text, shapes, 21 filters), done 23–25 Oct | — | See the improvements list |

## Quanta Scan

| Fact | Status | Note |
|---|---|---|
| Finds the page; Auto takes the photo when steady | ✓ design | "Page found · hold steady", Settings: "Take the photo by itself" |
| Document, Book, Whiteboard, ID card | ✓ design | |
| Retake, crop, rotate, filters; reorder or delete pages | ✓ design | |
| Text recognised on save, English and Bangla built in | ✓ design | **Changed today** (said Bangla downloads) |
| A4, Letter or as photographed; PDF or images | ✓ design | |
| Photos stay inside Quanta, deleted after saving, never to the gallery, nothing uploaded | ✓ design | Settings › Quanta Scan |
| From ⋮ menu, Quanta's icon, a widget | ✓ design | |
| Saved to Download › Quanta Scan | ✓ design | The site says scans "land in Quanta PDF, first in Recent": both true |
| Status "In development" | ⚠ you | Next after OCR in the 25 Oct plan; still right? |

## Exciton

| Fact | Status | Note |
|---|---|---|
| Reads a page only when asked ("This page" chip) | ✓ design | |
| Answers show their sources (numbered) and the model | ✓ design | v28 |
| Never acts by itself | ✓ source | Your standing rule |
| Don't save this chat | ✓ design | In the chat's ⋮ (v28) |
| Asks before a chat first goes online; "What Exciton knows", kept only when you say "remember" | ✓ design | v45–v46. Not on the site yet. |
| Voice: full-window mode with live captions | ✓ source | Linux dev72 plan (Whisper + Piper) |

## Compare table (home page)

The other browsers' columns (Firefox, Chrome, Brave: usage data, account, PDF tools, scanner,
blocking, AI, platforms, licence) are from their own documentation as of October. ⚠ Re-check the
week before launch: browsers change these often.

## Help page menu paths (Android), fixed today to match v46

Settings › Quanta Shield › Hide cookie notices · Settings › Address bar and toolbar (Top / Bottom,
Hide bars while scrolling) · Settings › Theme and colour · Settings › Delete browsing data (under
Privacy and security) · Settings › Open links in apps (Ask each time / Open in the app / Stay in Quanta).
