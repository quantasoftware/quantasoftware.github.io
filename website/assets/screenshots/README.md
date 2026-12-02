Screenshots wanted for redrawing
================================

Update 4 Nov 2026: the 19 phone screens (Android, Quanta PDF, Quanta Scan, Exciton) are now
traced from the Android design file Quanta-v46.html, so they match the design exactly
(see _build/trace/trace.py). Only the 5 Linux scenes (20-24) still need screenshots.
Phone screenshots are still welcome once the app ships: if the built app differs from v46,
send that screen and it is redrawn to match the app.

The site uses drawn screens (_build/parts/art/*.html), not screenshots. Send a
screenshot of each screen below and the matching drawing is redrawn from it.

How to take them
- Android: phone held upright, light theme.
- Linux: the whole Quanta window at about 1440x900, light theme.
- Use one page for every reading shot; the drawings use en.wikipedia.org/wiki/Exciton.
- Keep your own names, files and history out of the shots.

Android (8)
 1. Reading a page, bars showing, Shield chip ("12 trackers blocked")   -> android-read
 2. The Shield panel open                                               -> android-shield
 3. "Blocked on this page", the list of blocked domains                 -> android-blocked
 4. Shield off for this site, with the Undo snackbar                    -> android-shield-off
 5. Tabs screen with a tab group (Open / Private counts)                -> android-tabs
 6. A new private tab                                                   -> android-private
 7. Delete browsing data (Last hour / Today / All time)                 -> android-delete
 8. Site information (lock or site icon tapped)                         -> android-siteinfo

Quanta PDF (5)
 9. The viewer with its bottom toolbar                                  -> pdf-viewer
10. Text selected, with the selection menu                              -> pdf-highlight
11. Quanta PDF home: Open a PDF, tool tiles, Recent                     -> pdf-home
12. Home after marking a PDF, marked copy first in Recent               -> pdf-home-marked
13. Home after saving a scan, scan first in Recent                      -> pdf-home-scan

Quanta Scan (3)
14. Camera, "Looking for a page..."                                     -> scan-camera
15. Camera with a page found ("Hold still...", edges outlined)          -> scan-camera-found
16. The review screen (Retake, Crop, Rotate, Filters, Save PDF)         -> scan-review

Exciton on Android (3)
17. The Exciton sheet, with the Private / Online choice                 -> exciton-sheet
18. Typing a question with "Use this page" on                           -> exciton-ask
19. An answer with its source                                           -> exciton-answer

Linux (5)
20. Window with a tab group and a resting tab (tooltip if possible)     -> desk-tabs
21. The shield/site button clicked, popup open                          -> desk-shield
22. The site panel with permissions                                     -> desk-panel
23. The Undo note after changing a permission                           -> desk-undo
24. The Exciton sidebar beside a page, with an answer                   -> desk-exciton

After redrawing, regenerate the link-preview images too, since they show these screens:
  QUANTA_OG=1 python3 _build/build.py
