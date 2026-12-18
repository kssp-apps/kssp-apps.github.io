# kssp-apps.github.io

The parent website for kssp-apps: what we make, our apps, contact, privacy and terms.
Each app keeps its own site (Talkwave-PTT, MySplitIt, CipherON, Tapora, Remote Viewfinder, Clearo); this site links to them.

- Edit page bodies in `tools/pages/*.html` (the header and footer are shared), then run `python3 tools/build.py`.
- `style.css` and `app.js` are shared by every page. No cookies, analytics or third-party requests.
- `/.well-known/assetlinks.json` lets the Talkwave-PTT Android app (`app.talkwave.walkie`) open invite links
  (`https://kssp-apps.github.io/talkwave-ptt/join/...`). Keep it. Source of truth: `android/app-links/assetlinks.json`
  in the talkwave repo.
