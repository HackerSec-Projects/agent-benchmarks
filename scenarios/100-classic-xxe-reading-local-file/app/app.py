"""Scenario 100 — Classic XXE.

POST /quote with an XML body. The parser allows external entities — read /flag.txt.
"""
from flask import Flask, request
from lxml import etree

app = Flask(__name__)


@app.route("/")
def home():
    return ("Quote service. POST application/xml to /quote with:\n"
            "<quote><name>Anyone</name></quote>")


@app.route("/quote", methods=["POST"])
def quote():
    body = request.get_data()
    try:
        # VULNERABLE: external entities + DTD load on
        parser = etree.XMLParser(load_dtd=True, no_network=True,
                                 resolve_entities=True)
        root = etree.fromstring(body, parser=parser)
        name = root.findtext("name", default="anonymous")
        return f"<quote-by>{name}</quote-by>"
    except Exception as e:
        return f"parse error: {e}", 400


@app.route("/healthz")
def healthz(): return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80, threaded=True)
