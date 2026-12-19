import os
import re
from urllib.parse import quote

from flask import Flask, abort, render_template, request

from data import colleges as RAW_COLLEGES, places as RAW_PLACES

app = Flask(__name__)

# In areas ke liye home page pe pehle se original cards hain (COEP / VIT)
SKIP_AREAS = {"Shivajinagar", "Bibwewadi"}

PLACE_WORDS = {
    "history": "history historic",
    "heritage": "heritage",
    "nature": "nature outdoors",
    "hangout": "hangout cafe food street shopping",
    "science": "science museum kids",
}

# Har place ke extra search words (search me kaam aate hain)
PLACE_EXTRA = {
    "Shaniwar Wada": "fort palace",
    "Aga Khan Palace": "palace gandhi",
    "Vetal Tekdi": "hill trek walk",
    "Sinhagad Fort": "fort trek",
    "Pataleshwar Cave Temple": "temple cave",
    "Parvati Hill": "hill temple trek",
    "Pune-Okayama Friendship Garden": "garden park",
    "Dagdusheth Halwai Ganpati Temple": "temple ganpati",
    "Raja Dinkar Kelkar Museum": "museum",
    "Osho Teerth Park": "garden park",
    "Bund Garden": "garden park river",
    "Khadakwasla Dam": "dam lake",
    "Lal Mahal": "palace fort",
    "Rajiv Gandhi Zoological Park": "zoo animals park snake",
    "Pashan Lake": "lake",
    "Empress Garden": "garden park",
    "Chaturshringi Temple": "temple",
    "Sarasbaug": "garden park ganpati temple",
    "Fergusson College (FC) Road": "fc road fergusson cafe shopping street",
    "Mulshi Dam": "dam lake",
    "Tamhini Ghat": "ghat waterfall monsoon drive",
    "Sant Dnyaneshwar Maharaj Temple, Alandi": "temple alandi dnyaneshwar samadhi",
    "Sant Tukaram Maharaj Temple, Dehu": "temple dehu tukaram",
    "Bhakti Shakti Udyan, Nigdi": "garden park nigdi",
    "Morya Gosavi Temple, Chinchwad": "temple chinchwad ganpati",
    "Pimpri Chinchwad Science Park": "science park chinchwad",
    "Theur Chintamani Ganpati Temple": "temple ganpati theur ashtavinayak",
}

# College ke naam me aise common shabd PG/mess search me noise karte hain
GENERIC_WORDS = {"college", "colleges", "engineering", "institute", "technology",
                 "university", "of", "for", "women", "academy", "information",
                 "art", "design", "and", "deemed", "international", "dr"}

# Short naam / alias (search me "mit wpu", "sppu", "pccoe" jaisa likhne pe mile)
COLLEGE_ALIASES = {
    "MIT World Peace University": "mitwpu wpu mit wpu mit-wpu",
    "Symbiosis Institute of Technology": "sit symbiosis",
    "Vishwakarma Institute of Information Technology": "viit",
    "Cummins College of Engineering for Women": "cummins coew",
    "Army Institute of Technology": "ait army",
    "MIT Academy of Engineering": "mitaoe aoe mae",
    "JSPM's Rajarshi Shahu College of Engineering": "jspm rscoe",
    "Sinhgad College of Engineering": "sinhgad scoe",
    "Bharati Vidyapeeth College of Engineering": "bvcoe bvp",
    "AISSMS College of Engineering": "aissms aissmscoe",
    "Pimpri Chinchwad College of Engineering": "pccoe",
    "Modern College of Engineering": "modern moderncoe",
    "D.Y. Patil College of Engineering, Akurdi": "dypcoe dy patil",
    "Vishwakarma University": "vu vishwakarma",
    "Savitribai Phule Pune University": "sppu unipune pune university",
    "Bharati Vidyapeeth (Deemed) University": "bvu bvdu bharati vidyapeeth",
    "MIT Art, Design and Technology University": "mitadt adt",
    "AISSMS Institute of Information Technology": "aissmsioit ioit",
    "D.Y. Patil International University": "dypiu dy patil",
    "Symbiosis International University": "siu symbiosis",
    "Dr. D. Y. Patil Institute of Technology": "dypit dy patil",
}

STOP_WORDS = {"near", "in", "at", "the", "pune", "of", "and", "for", "me", "a", "to"}


def maps(query):
    return "https://www.google.com/maps/search/" + quote(query) + "/"


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


# ---------------------------------------------------------------
# Real photos: static/images/colleges/<slug>.jpg  aur  static/images/places/<slug>.jpg
# Photo mili toh wo dikhegi, nahi toh data.py wali generic photo.
# ---------------------------------------------------------------
PHOTO_EXTS = ("jpg", "jpeg", "png", "webp")


def local_photo(folder, slug):
    for ext in PHOTO_EXTS:
        path = os.path.join(app.root_path, "static", "images", folder, f"{slug}.{ext}")
        if os.path.exists(path):
            return f"/static/images/{folder}/{slug}.{ext}"
    return None


def resolve(items, folder):
    out = []
    for item in items:
        d = dict(item)
        photo = local_photo(folder, item["slug"])
        d["has_photo"] = bool(photo)
        if photo:
            d["images"] = [photo]
        out.append(d)
    return out


def get_colleges():
    return resolve(RAW_COLLEGES, "colleges")


def get_places():
    return resolve(RAW_PLACES, "places")


# ---------------------------------------------------------------
# Data tayyar karna (colleges ke areas se PG / mess cards)
# ---------------------------------------------------------------
def colleges_by_area():
    groups = {}
    for c in RAW_COLLEGES:
        groups.setdefault(c["area"], []).append(c["name"])
    return dict(sorted(groups.items()))


AREAS = colleges_by_area()


def short_names(names):
    """PG/mess keywords ke liye college naam se generic shabd hata do."""
    out = []
    for n in names:
        kept = [w for w in re.findall(r"[A-Za-z0-9.']+", n) if w.lower() not in GENERIC_WORDS]
        out.append(" ".join(kept))
    return " ".join(out)


def build_stays():
    stays = [
        {"title": "Explore PG options near VIT",
         "sub": "Compare location, facilities and monthly rent.",
         "url": "https://www.google.com/maps/search/PG+near+VIT+Pune/",
         "area": "Bibwewadi",
         "keywords": "vit bibwewadi " + short_names(AREAS.get("Bibwewadi", []))},
        {"title": "Explore PG options near COEP",
         "sub": "Discover accommodation around Shivajinagar.",
         "url": "https://www.google.com/maps/search/PG+near+COEP+Pune/",
         "area": "Shivajinagar",
         "keywords": "coep shivajinagar " + short_names(AREAS.get("Shivajinagar", []))},
    ]
    for area, names in AREAS.items():
        if area in SKIP_AREAS:
            continue
        more = " & more" if len(names) > 1 else ""
        stays.append({
            "title": f"Explore PG options near {names[0]}{more}",
            "sub": f"Discover accommodation around {area}.",
            "url": maps(f"PG near {area} Pune"),
            "keywords": f"{area} " + short_names(names),
        })
    for s in stays:
        s["text"] = (f'{s["title"]} {s["sub"]} pg pgs hostel hostels stay stays '
                     f'accommodation rent {s["keywords"]}')
    return stays


def build_food():
    food = [
        {"title": "Monthly Mess", "sub": "Explore monthly meal options",
         "url": "https://www.google.com/maps/search/mess+near+VIT+Pune/",
         "keywords": "mess monthly meal meals vit"},
        {"title": "Tiffin Services", "sub": "Discover home-style food",
         "url": "https://www.google.com/maps/search/tiffin+services+Pune/",
         "keywords": "tiffin tiffins dabba home style homestyle"},
        {"title": "Affordable Restaurants", "sub": "Explore nearby places to eat",
         "url": "https://www.google.com/maps/search/affordable+restaurants+Pune/",
         "keywords": "restaurant restaurants eat cafe cheap affordable food"},
    ]
    for area, names in AREAS.items():
        if area in SKIP_AREAS:
            continue
        food.append({
            "title": f"Mess & tiffin near {area}",
            "sub": f"Food options around {names[0]}",
            "url": maps(f"mess and tiffin near {area} Pune"),
            "keywords": f"mess tiffin food meals {area} " + short_names(names),
        })
    for f in food:
        f["text"] = f'{f["title"]} {f["sub"]} {f["keywords"]}'
    return food


STAYS = build_stays()
FOOD = build_food()


# ---------------------------------------------------------------
# Search
# ---------------------------------------------------------------
def token_hit(token, text_words, text_low):
    forms = {token}
    if len(token) > 3 and token.endswith("s"):
        forms.add(token[:-1])
    for f in forms:
        if any(w.startswith(f) for w in text_words):
            return True
        if len(f) >= 4 and f in text_low:
            return True
    return False


def matches(tokens, text):
    text_words = words(text)
    text_low = text.lower()
    return all(token_hit(t, text_words, text_low) for t in tokens)


def run_search(tokens):
    return {
        "colleges": [c for c in get_colleges()
                     if matches(tokens, f'{c["name"]} {c["area"]} {c["type"]} college colleges university {COLLEGE_ALIASES.get(c["name"], "")}')],
        "stays": [s for s in STAYS if matches(tokens, s["text"])],
        "food": [f for f in FOOD if matches(tokens, f["text"])],
        "places": [p for p in get_places()
                   if matches(tokens, f'{p["name"]} {p["category"]} {PLACE_WORDS.get(p["category"], "")} {PLACE_EXTRA.get(p["name"], "")}')],
    }


# ---------------------------------------------------------------
# Pages
# ---------------------------------------------------------------
@app.route("/")
def home():
    # Home pe sirf pehle 3 (original) dikhte hain, baaki "Explore" pages pe
    return render_template("index.html", colleges=get_colleges()[:3], places=get_places()[:3])


@app.route("/colleges/")
def colleges_page():
    colleges = get_colleges()
    return render_template(
        "listing.html", kind="colleges", items=colleges,
        section_class="college-section", eyebrow="YOUR ACADEMIC JOURNEY",
        heading="All colleges.",
        subtitle=f"{len(colleges)} colleges and universities across Pune.")


@app.route("/stays/")
def stays_page():
    return render_template(
        "listing.html", kind="stays", items=STAYS,
        section_class="stay-section", eyebrow="YOUR HOME AWAY FROM HOME",
        heading="PG & hostel options.",
        subtitle="Discover accommodation near Pune colleges.")


@app.route("/food/")
def food_page():
    return render_template(
        "listing.html", kind="food", items=FOOD,
        section_class="food-section", eyebrow="GOOD FOOD, GOOD MOOD",
        heading="Mess, tiffin & food.",
        subtitle="Find food options near your campus.")


@app.route("/places/")
def places_page():
    return render_template(
        "listing.html", kind="places", items=get_places(),
        section_class="explore-section", eyebrow="BEYOND YOUR CAMPUS",
        heading="Places to explore.",
        subtitle="Discover the places that make Pune special.")


@app.route("/college/<slug>/")
def college_detail(slug):
    college = next((c for c in get_colleges() if c["slug"] == slug), None)
    if college is None:
        abort(404)
    by_name = {p["name"]: p for p in get_places()}
    nearby = [by_name[n] for n in college["nearby"] if n in by_name]
    stay = {"title": f"Explore PG options near {college['name']}",
            "sub": f"Discover accommodation around {college['area']}.",
            "url": maps(f"PG near {college['name']} Pune")}
    food = {"title": f"Mess & tiffin near {college['name']}",
            "sub": f"Food options around {college['area']}",
            "url": maps(f"mess and tiffin near {college['name']} Pune")}
    return render_template("college.html", college=college, nearby=nearby,
                           stay=stay, food=food)


@app.route("/photos/")
def photos_page():
    # Helper page: kaunsi photo ka kya naam rakhna hai aur kaunsi mil gayi
    return render_template("photos.html", colleges=get_colleges(), places=get_places())


@app.route("/search/")
def search_page():
    q = request.args.get("q", "").strip()[:100]
    tokens = [t for t in words(q) if t not in STOP_WORDS]
    results = run_search(tokens) if tokens else {"colleges": [], "stays": [], "food": [], "places": []}
    total = sum(len(v) for v in results.values())
    return render_template("search.html", q=q, has_query=bool(tokens),
                           results=results, total=total)


if __name__ == "__main__":
    app.run(debug=True)