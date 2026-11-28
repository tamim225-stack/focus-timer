# Focus Timer

A calm focus timer you can install like an app on your phone or computer. It works fully offline (except the first use of Camera check).

**Open or install it:** https://tamim225-stack.github.io/focus-timer/

- Tap the big time to start or pause. Focus sessions are followed by short and long breaks.
- To-do list: tap a task to cross it off, double-tap to rename it, and throw a crossed-off task away to delete it.
- The clock icon next to a task runs a stopwatch for it, which continues from where you last stopped.
- Task log: a daily pie chart of time spent per task.
- Themes, 7 timer styles, 11 wall-clock styles, a ticking sound, a fade setting and a movable, resizable layout.
- Camera check (optional, menu → Camera check): notices within about a second if you're reading, on your phone, looking away, closing your eyes or away from the desk, and pauses focus time while you're not studying. The video is processed on your device and never uploaded. The first use needs internet to download the detection models (about 11 MB). Tap the status line under the timer for a small preview and live numbers.

## Install it

Once the app is published (for example on GitHub Pages):

- **Android (Chrome):** open the link, tap **⋮ → Add to Home screen → Install**.
- **Windows (Chrome or Edge):** open the link and click the **Install** icon in the address bar.
- **iPhone/iPad (Safari):** tap **Share → Add to Home Screen**.

Your tasks and settings stay on each device and are not synced between devices.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole app (HTML, CSS and JavaScript in one file) |
| `manifest.webmanifest` | App name, icons and colours used when it's installed |
| `sw.js` | Service worker that saves the app on the device for offline use |
| `icons/` | App icons |
| `tools/make_icons.py` | Redraws the icons (standard-library Python only) |

## Run it locally

```powershell
python -m http.server 8766 --bind 127.0.0.1
```

Then open http://localhost:8766. The offline worker only runs over `https://` or on `localhost`, not when you double-click the file.

## Publishing an update

After changing `index.html`, raise `VERSION` in `sw.js` (for example to `focus-timer-v2`). Installed copies then fetch the new version the next time they're online.
