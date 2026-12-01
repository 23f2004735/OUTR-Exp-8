from flask import Flask, render_template, Response, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/robots.txt")
def robots():
    sitemap_url = request.url_root + "sitemap.xml"
    content = f"User-agent: *\nAllow: /\nSitemap: {sitemap_url}\n"
    return Response(content, mimetype="text/plain")

@app.route("/sitemap.xml")
def sitemap():
    base_url = request.url_root.rstrip("/")
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{base_url}/</loc>
    <priority>1.0</priority>
  </url>
</urlset>"""
    return Response(xml, mimetype="application/xml")

@app.route("/sitemap")
def html_sitemap():
    pages = [
        {"name": "Home", "url": "/", "desc": "Main landing page and feature overview."},
        {"name": "HTML Sitemap", "url": "/sitemap", "desc": "Human-readable directory of all pages on this site."},
        {"name": "XML Sitemap", "url": "/sitemap.xml", "desc": "Machine-readable sitemap for search engine crawlers."},
        {"name": "Robots.txt", "url": "/robots.txt", "desc": "Crawler indexing rules for Google and other bots."},
    ]
    return render_template("sitemap.html", pages=pages)

if __name__ == "__main__":
    app.run(debug=True)