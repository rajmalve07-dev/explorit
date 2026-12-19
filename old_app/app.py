import os

from dotenv import load_dotenv
from flask import Flask, render_template
from supabase import create_client

load_dotenv()

app = Flask(__name__)

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_ANON_KEY = os.environ["SUPABASE_ANON_KEY"]
supabase = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)


def fetch(table):
    """Table se published rows lao (purane pehle, phir A-Z)."""
    try:
        return (supabase.table(table).select("*")
                .eq("is_published", True)
                .order("sort_order").order("name")
                .execute().data or [])
    except Exception as e:
        app.logger.error("Could not fetch %s: %s", table, e)
        return []


@app.route("/")
def home():
    return render_template(
        "index.html",
        colleges=fetch("colleges"),
        places=fetch("places"),
    )


if __name__ == "__main__":
    app.run(debug=True)