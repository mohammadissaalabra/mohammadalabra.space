# -*- coding: utf-8 -*-
"""Builds the whole of mohammadalabra.space next to itself: every page in
English and Arabic, the stylesheet, the script and the sitemap.
Run this file. The shared shell is in shell.py, the page copy in
pages_en.py and pages_ar.py."""
import os
from shell import BASE, TODAY, OUT, write, write_assets
import pages_en   # noqa: F401  - writes the English pages on import
import pages_ar   # noqa: F401  - writes the Arabic pages on import

# ---------------------------------------------------------------- SITEMAP
PAGES = [("", "1.0", "ar.html"),
         ("about.html", "0.8", "ar-about.html"),
         ("work.html", "0.9", "ar-work.html"),
         ("cases.html", "0.8", "ar-cases.html"),
         ("experience.html", "0.8", "ar-experience.html"),
         ("contact.html", "0.7", "ar-contact.html")]

sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
      '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for en_page, pr, ar_page in PAGES:
    en_url = "%s/%s" % (BASE, en_page)
    ar_url = "%s/%s" % (BASE, ar_page)
    for loc, prio in ((en_url, pr), (ar_url, pr)):
        sm += ['  <url>',
               '    <loc>%s</loc>' % loc,
               '    <xhtml:link rel="alternate" hreflang="en" href="%s"/>' % en_url,
               '    <xhtml:link rel="alternate" hreflang="ar" href="%s"/>' % ar_url,
               '    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % en_url,
               '    <lastmod>%s</lastmod>' % TODAY,
               '    <changefreq>monthly</changefreq>',
               '    <priority>%s</priority>' % prio,
               '  </url>']
sm.append('</urlset>')
write("sitemap.xml", "\n".join(sm) + "\n")

write_assets()
