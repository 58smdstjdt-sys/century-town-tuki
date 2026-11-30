#!/usr/bin/env python3
"""Kokoaa index.html:n ja privacy.html:n osat/-kansion kielikohtaisista osioista (fi, sv, en, de, es)."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIELET = ["fi", "sv", "en", "de", "es"]
VALIKKO = ('  <p class="lang"><a href="#fi">Suomi</a> · <a href="#sv">Svenska</a> · <a href="#en">English</a> · '
           '<a href="#de">Deutsch</a> · <a href="#es">Español</a></p>')
TYYLI = """<style>
  :root { color-scheme: light dark; }
  body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 640px;
         margin: 0 auto; padding: 32px 20px 64px; line-height: 1.6; color: #2e2619; background: #f6efe0; }
  header { display: flex; align-items: center; gap: 14px; margin-bottom: 8px; }
  header img { width: 64px; height: 64px; border-radius: 14px; box-shadow: 0 2px 8px rgba(60, 40, 10, 0.18); }
  header span { font-family: Georgia, "Iowan Old Style", serif; font-size: 1.35rem; letter-spacing: 0.02em; }
  h1 { font-family: Georgia, "Iowan Old Style", serif; font-size: 1.6rem; margin-bottom: 0.2em; color: #5a3a17; }
  h2 { font-size: 1.15rem; margin-top: 2em; }
  h3 { font-size: 1rem; margin: 1.2em 0 0.2em; }
  p, li { margin: 0.5em 0; }
  a { color: #8a4a17; }
  .card { background: #fffaf0; border: 1px solid #e4d6b8; border-radius: 12px; padding: 18px 20px; margin: 1.2em 0; }
  .lang { font-size: 0.95rem; }
  hr { margin-top: 3em; border: none; border-top: 1px solid #e4d6b8; }
  footer { margin-top: 3em; font-size: 0.85rem; opacity: 0.7; }
  /* Viimeisenä, jotta tumman tilan värit voittavat yleiset säännöt */
  @media (prefers-color-scheme: dark) {
    body { color: #efe6d4; background: #1b1712; }
    h1 { color: #e9c48f; }
    a { color: #e8b27a; }
    .card { background: #262019; border-color: #3d3326; }
    hr { border-top-color: #3d3326; }
  }
</style>"""


def kokoa(osa, tiedosto, otsikko):
    osiot = "\n  <hr />\n".join((HERE / "osat" / f"{osa}-{k}.html").read_text().rstrip() for k in KIELET)
    sivu = f"""<!doctype html>
<html lang="fi">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Century Town – {otsikko}</title>
<link rel="icon" href="kuvake.png" />
{TYYLI}
</head>
<body>
  <header><img src="kuvake.png" alt="" /><span>Century Town</span></header>
{VALIKKO}

{osiot}

  <footer>© 2026 Someset Oy</footer>
</body>
</html>
"""
    (HERE / tiedosto).write_text(sivu)


kokoa("tuki", "index.html", "Tuki / Support")
kokoa("tietosuoja", "privacy.html", "Tietosuoja / Privacy")
print("index.html ja privacy.html koottu")
