# Real screens for the website

`assets/shots/q-*-light.webp` and `-dark.webp` are Quanta for Linux and Exciton as they are: each is the
apps' own window UI (`~/quanta/ui`, `~/quanta/dashboard`, `~/exciton-app/panel`) with its own CSS, scripts,
colours (`design.ts`, Exciton's `tokens.ts`) and Phosphor icons, run in Chromium with the main process
stood in for. Only the page inside the card (Wikipedia's "Exciton", arXiv, a map) is drawn here.

The desktop apps still draw Exciton's older mark (thin arcs, a blue core); `latest_mark.py` puts the latest logo
(v128, matte arcs and a ruby sphere, as `EXMARK` in build.py) in its place in every scene.

Make them again after the apps. look changes (Playwright for Python, Node):

    cd website/_build/shots && python3 scenes.py            # every scene, then assets/shots/*.webp
    python3 scenes.py lock choose                          # some of them

`QUANTA_DIR` and `EXCITON_DIR` point elsewhere than `~/quanta` and `~/exciton-app`.

| Scene | Shows | Used on |
|---|---|---|
| read | a resting tab's card over a page, tab groups | Linux hero, home family card, Linux link preview |
| lock | the site panel from the lock | Linux step 1, home Linux section |
| choose | a permission's choices | Linux step 2 |
| ask | a site asking for location, the note under the lock | Linux step 3 |
| xapp | Exciton as its own app: chats rail, an answer with sources | Exciton hero |
| newtab | the new tab page | home hero |
