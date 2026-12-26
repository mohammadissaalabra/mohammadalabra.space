# -*- coding: utf-8 -*-
"""Builds the whole of mohammadalabra.space next to itself: every page in
English and Arabic, the stylesheet, the script and the sitemap.
Run this file. The shared shell is in shell.py, the page copy in
pages_en.py and pages_ar.py."""
import os
from shell import BASE, TODAY, OUT, write, write_assets
import pages_en   # noqa: F401  - writes the English pages on import
import pages_ar   # noqa: F401  - writes the Arabic pages on import
import pages_blog  # noqa: F401  - writes the blog index, articles and feed

# ---------------------------------------------------------------- SITEMAP
PAGES = [("", "1.0", "ar.html"),
         ("about.html", "0.8", "ar-about.html"),
         ("work.html", "0.9", "ar-work.html"),
         ("cases.html", "0.8", "ar-cases.html"),
         ("experience.html", "0.8", "ar-experience.html"),
         ("contact.html", "0.7", "ar-contact.html"),
         ("blog.html", "0.9", "ar-blog.html")]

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
# articles are written in one language only, so they carry no hreflang pair
for p in pages_blog.POSTS:
    sm += ['  <url>',
           '    <loc>%s/%s</loc>' % (BASE, p["slug"]),
           '    <lastmod>%s</lastmod>' % p["date"],
           '    <changefreq>yearly</changefreq>',
           '    <priority>0.7</priority>',
           '  </url>']
sm.append('</urlset>')
write("sitemap.xml", "\n".join(sm) + "\n")

# ---------------------------------------------------------------- ROBOTS
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web",
           "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Perplexity-User",
           "Google-Extended", "Applebot", "Applebot-Extended", "Bingbot", "CCBot",
           "Amazonbot", "meta-externalagent", "cohere-ai", "YouBot", "DuckAssistBot",
           "MistralAI-User"]
robots = ["# mohammadalabra.space", "",
          "User-agent: *", "Allow: /", "",
          "# AI and answer-engine crawlers are welcome"]
for bot in AI_BOTS:
    robots += ["", "User-agent: %s" % bot, "Allow: /"]
robots += ["", "Sitemap: %s/sitemap.xml" % BASE, ""]
write("robots.txt", "\n".join(robots))

# ---------------------------------------------------------------- LLMS.TXT
LLM_PAGES = [
 ("index.html", "Mohammad Alabra — home",
  "Who he is, what he builds, and the key facts at a glance: role, location, experience, languages, availability and rate."),
 ("work.html", "Work — AI products and platforms",
  "The eight systems he has designed and built: AIBI Flow (Arabic/English natural language to SQL), AI Guard (generative-AI governance), Bayan (Arabic-first project management), a computer-vision platform, agentic workflow automation, AIoT monitoring, solar PV design tooling and compliance engines."),
 ("experience.html", "Experience and skills",
  "Career since 2005 role by role, and the full technical stack: agentic AI, LangGraph, CrewAI, RAG, computer vision, Python, FastAPI, SQL, Azure, GCP, Oracle Fusion."),
 ("cases.html", "Case studies",
  "Two engagements with the problem, the solution and the agreed success measures: video safety monitoring over existing cameras, and NPHIES integration with AI validation."),
 ("about.html", "About",
  "Background, how he engages with clients, awards (Orange Jordan CSR Award 2018, Umniah IoT Hackathon 2017), education and languages."),
 ("contact.html", "Contact and FAQ",
  "How to reach him, availability, regions, languages, technologies and rate, as direct question-and-answer pairs."),
 ("ar.html", "النسخة العربية — الرئيسية",
  "Arabic home page: the same profile written in Arabic for Arabic-language queries."),
 ("ar-work.html", "النسخة العربية — المنتجات والمنصّات", "Arabic version of the work page."),
 ("ar-experience.html", "النسخة العربية — الخبرات والمهارات", "Arabic version of the experience page."),
 ("ar-cases.html", "النسخة العربية — دراسات الحالة", "Arabic version of the case studies."),
 ("ar-about.html", "النسخة العربية — نبذة", "Arabic version of the about page."),
 ("ar-contact.html", "النسخة العربية — تواصل وأسئلة شائعة", "Arabic version of the contact page and FAQ."),
 ("blog.html", "Writing — articles index",
  "Every article, in English and Arabic, with its date and language. Also available as RSS at /feed.xml."),
 ("ar-blog.html", "النسخة العربية — مقالات", "Arabic index of the same articles."),
]
llms = ["# Mohammad Alabra (محمد العبره)", "",
        "> Solutions architect and AI systems engineer in Amman, Jordan, and Founder "
        "and CTO of RAIOTTECH (Remal AI & IoT). He builds production AI systems for "
        "organisations in Jordan and the Gulf: agentic AI workflows, bilingual "
        "Arabic-English natural-language-to-SQL, generative-AI governance, computer "
        "vision and CCTV analytics, and AIoT monitoring. Available for full-time, "
        "contract and freelance work, remote, from 50 US dollars per hour.", "",
        "Every page exists in English and in Arabic; the Arabic pages are listed "
        "below and linked from each English page with hreflang.", "",
        "## Pages", ""]
for page, title, desc in LLM_PAGES:
    url = "%s/%s" % (BASE, "" if page == "index.html" else page)
    llms.append("- [%s](%s): %s" % (title, url, desc))
llms += ["", "## Articles", "",
         "Each article is published in the language it was written in; none is "
         "machine-translated. Arabic articles are marked.", ""]
for p in pages_blog.POSTS:
    llms.append("- [%s](%s/%s) — %s, %s. %s"
                % (p["title"], BASE, p["slug"], p["date"],
                   "Arabic" if p["lang"] == "ar" else "English", p["dek"]))
llms += ["", "## Also", "",
         "- [RAIOTTECH, his company](https://raiottech.com): the AI and IoT company he founded in October 2022.",
         "- [LinkedIn profile](https://www.linkedin.com/in/mohammadalabra): his professional profile.",
         "- [Sitemap](%s/sitemap.xml): every page in both languages with hreflang pairs." % BASE,
         "- [RSS feed](%s/feed.xml): new articles as they are published." % BASE,
         ""]
write("llms.txt", "\n".join(llms))

write_assets()

# the blog's own rules live with the blog, and are appended to the one stylesheet
css_path = os.path.join(OUT, "assets", "site.css")
with open(css_path, "a", encoding="utf-8") as f:
    f.write(pages_blog.BLOG_CSS)
print("%-18s %6d bytes (with blog rules)" % ("assets/site.css", os.path.getsize(css_path)))
