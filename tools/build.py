#!/usr/bin/env python3
"""Builds the kssp-apps.github.io pages from one shared header and footer.

Edit the page bodies in tools/pages/*.html, then run:  python3 tools/build.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "tools" / "pages"
SITE = "https://kssp-apps.github.io/"

MARK = """<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect x=".5" y=".5" width="31" height="31" rx="7.5" fill="#2C2C2A" stroke="#ffffff" stroke-opacity=".14"/><g opacity=".6"><rect x="4" y="4" width="11.5" height="11.5" rx="3" fill="#f0997b"/><rect x="16.5" y="4" width="11.5" height="11.5" rx="3" fill="#5dcaa5"/><rect x="4" y="16.5" width="11.5" height="11.5" rx="3" fill="#afa9ec"/><rect x="16.5" y="16.5" width="11.5" height="11.5" rx="5.75" fill="#85b7eb"/></g><path d="M12.5 7.3H10v17.4h2.5" stroke="#16161a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M22.6 7.8 15.6 16l7 8.2" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>"""

SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

NAV = [("/index.html#apps", "Apps"), ("/index.html#approach", "Approach"), ("/index.html#faq", "FAQ"),
       ("/contact.html", "Contact"), ("/privacy.html", "Privacy"), ("/terms.html", "Terms")]


def header(current):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == current else ""}>{t}</a>' for h, t in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/index.html" aria-label="kssp-apps home">{MARK}<span>kssp-apps</span></a>
  <button class="icon-btn menu-btn" id="menu" aria-label="Menu" aria-expanded="false" aria-controls="nav">{MENU}</button>
  <nav class="nav" id="nav" aria-label="Main">{links}<button class="icon-btn" id="theme" type="button" aria-label="Switch theme">{SUN}</button></nav>
</div></header>"""


FOOTER = f"""<footer><div class="wrap">
  <div><a class="brand" href="/index.html">{MARK}<span>kssp-apps</span></a>
    <p style="margin-top:12px">Independent apps that are private by design.</p>
    <p>&copy; <span id="year">2026</span> kssp-apps</p></div>
  <div><h4>Apps</h4><ul>
    <li><a href="https://kssp-apps.github.io/talkwave-ptt/about/">Talkwave-PTT</a></li>
    <li><a href="https://mysplitit.github.io/">MySplitIt</a></li>
    <li><a href="https://kssp-apps.github.io/cipheron-site/">CipherON</a></li>
    <li><a href="https://kssp-apps.github.io/tapora-site/">Tapora</a></li>
    <li><a href="https://kssp-apps.github.io/remote-viewfinder-site/">Remote Viewfinder</a></li>
    <li><a href="https://kssp-apps.github.io/clearo-app/">Clearo</a></li></ul></div>
  <div><h4>Studio</h4><ul>
    <li><a href="/index.html#approach">How we build</a></li>
    <li><a href="/index.html#faq">FAQ</a></li>
    <li><a href="https://github.com/kssp-apps">GitHub</a></li></ul></div>
  <div><h4>Help</h4><ul>
    <li><a href="/contact.html">Contact</a></li>
    <li><a href="/privacy.html">Privacy</a></li>
    <li><a href="/terms.html">Terms</a></li></ul></div>
</div></footer>"""


def page(name, title, desc, body, extra_head=""):
    canonical = SITE + ("" if name == "index.html" else name)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#f7f7f5" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121212" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="website">
<meta property="og:site_name" content="kssp-apps">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'sha256-THEME'; base-uri 'self'; form-action 'none'">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css?v=2">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{extra_head}</head>
<body>
{header("/" + name)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="/app.js?v=1" defer></script>
</body>
</html>
"""


def main():
    import base64, hashlib
    theme = 'try{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}catch(e){}'
    digest = base64.b64encode(hashlib.sha256(theme.encode()).digest()).decode()
    for src in sorted(PAGES.glob("*.html")):
        text = src.read_text()
        meta = dict(re.findall(r"^<!--\s*(\w+):\s*(.*?)\s*-->$", text, re.M))
        body = re.sub(r"^<!--.*?-->\n", "", text, flags=re.M)
        head = ""
        ld = PAGES / (src.stem + ".jsonld")
        if ld.exists():
            head = '<script type="application/ld+json">' + ld.read_text().strip() + "</script>\n"
            digest_ld = base64.b64encode(hashlib.sha256(ld.read_text().strip().encode()).digest()).decode()
        else:
            digest_ld = None
        html = page(src.name, meta["title"], meta["description"], body.strip(), head)
        hashes = f"'sha256-{digest}'" + (f" 'sha256-{digest_ld}'" if digest_ld else "")
        html = html.replace("'sha256-THEME'", hashes)
        (ROOT / src.name).write_text(html)
        print("wrote", src.name)


if __name__ == "__main__":
    main()
