"""Build the GitHub Pages files (index.html, gallery.html at the repo root) from src/.

The files in src/ are written in claude.ai artifact format: page content only, with no
<!doctype>/<html>/<head>/<body>. This wraps them in a full page with the charset and
mobile viewport tags (and the small reset the artifact viewer normally adds), so they
work when opened directly in a browser or from GitHub Pages.
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
RESET = (':root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}'
         'body{margin:0}img{max-width:100%}[hidden]{display:none!important}')
for name in ('index.html', 'gallery.html'):
    src = (ROOT / 'src' / name).read_text()
    cut = src.index('<style>')               # title / meta / font links come before the first <style>
    head, body = src[:cut], src[cut:]
    page = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            + head.strip() + '\n<style>' + RESET + '</style>\n</head>\n<body>\n' + body.strip() + '\n</body>\n</html>\n')
    (ROOT / name).write_text(page)
    print('built', name, len(page))
