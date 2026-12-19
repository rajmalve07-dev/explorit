# ===============================================================
# EXPLORIT DATA
# Naya college ya place add karna ho toh ek line copy karke paste karo.
#
# REAL PHOTOS: static/images/colleges/<slug>.jpg  (college ki photo)
#              static/images/places/<slug>.jpg    (place ki photo)
# Photo nahi hogi toh neeche wali generic (stock) photo dikhegi.
# Kaunsi photo ka kya naam rakhna hai wo browser me /photos page pe dikhta hai.
# ===============================================================

IMG_COLLEGE_1 = "https://images.unsplash.com/photo-1562774053-701939374585?w=800"
IMG_COLLEGE_2 = "https://images.unsplash.com/photo-1564981797816-1043664bf78d?w=800"
IMG_COLLEGE_3 = "https://images.unsplash.com/photo-1498243691581-b145c3f54a5a?w=800"

IMG_HISTORY  = "https://images.unsplash.com/photo-1600100397608-f010e6e94c2b?w=800"
IMG_HERITAGE = "https://images.unsplash.com/photo-1511818966892-d7d671e672a2?w=800"
IMG_NATURE   = "https://images.unsplash.com/photo-1472396961693-142e6e269027?w=800"

COLLEGE_IMAGES = [IMG_COLLEGE_1, IMG_COLLEGE_2, IMG_COLLEGE_3]
PLACE_IMAGES = {
    "history": IMG_HISTORY,
    "heritage": IMG_HERITAGE,
    "nature": IMG_NATURE,
    "hangout": IMG_COLLEGE_1,
    "science": IMG_COLLEGE_2,
}

# ---------------------------------------------------------------
# Har area ke aaspaas ke places (naam neeche _places list se match hone chahiye)
# ---------------------------------------------------------------
NEAR_SHIVAJINAGAR = ["Pataleshwar Cave Temple", "Fergusson College (FC) Road", "Shaniwar Wada",
                     "Vetal Tekdi", "Chaturshringi Temple"]
NEAR_SOUTH_PUNE = ["Rajiv Gandhi Zoological Park", "Parvati Hill", "Sarasbaug"]
NEAR_KONDHWA = ["Rajiv Gandhi Zoological Park", "Empress Garden", "Sarasbaug"]
NEAR_KOTHRUD = ["Vetal Tekdi", "Pune-Okayama Friendship Garden", "Pashan Lake"]
NEAR_KARVE_NAGAR = ["Vetal Tekdi", "Pune-Okayama Friendship Garden", "Khadakwasla Dam"]
NEAR_LAVALE = ["Mulshi Dam", "Tamhini Ghat", "Pashan Lake"]
NEAR_PIMPRI_CHINCHWAD = ["Bhakti Shakti Udyan, Nigdi", "Pimpri Chinchwad Science Park",
                         "Morya Gosavi Temple, Chinchwad"]
NEAR_KENNEDY_ROAD = ["Bund Garden", "Shaniwar Wada", "Aga Khan Palace", "Empress Garden",
                     "Osho Teerth Park"]
NEAR_GANESHKHIND = ["Chaturshringi Temple", "Pashan Lake", "Vetal Tekdi",
                    "Pataleshwar Cave Temple", "Fergusson College (FC) Road"]

# (slug, naam, area, type, website, aaspaas ke places)
# type: "engineering" ya "university" | website: None likho agar link nahi dena
_colleges = [
    ("coep", "COEP Technological University", "Shivajinagar", "engineering", "https://www.coeptech.ac.in/", NEAR_SHIVAJINAGAR),
    ("vit-pune", "VIT Pune", "Bibwewadi", "engineering", "https://www.vit.edu/",
     ["Rajiv Gandhi Zoological Park", "Parvati Hill", "Sarasbaug", "Dagdusheth Halwai Ganpati Temple"]),
    ("pict-pune", "PICT Pune", "Dhankawadi", "engineering", "https://www.pict.edu/", NEAR_SOUTH_PUNE),
    ("mit-wpu", "MIT World Peace University", "Kothrud", "university", "https://mitwpu.edu.in/", NEAR_KOTHRUD),
    ("sit-pune", "Symbiosis Institute of Technology", "Lavale", "engineering", "https://www.sitpune.edu.in/", NEAR_LAVALE),
    ("viit", "Vishwakarma Institute of Information Technology", "Kondhwa", "engineering", "https://www.viit.ac.in/", NEAR_KONDHWA),
    ("cummins-coew", "Cummins College of Engineering for Women", "Karve Nagar", "engineering", "https://www.cumminscollege.in/", NEAR_KARVE_NAGAR),
    ("ait-pune", "Army Institute of Technology", "Dighi", "engineering", "https://www.aitpune.com/",
     ["Sant Dnyaneshwar Maharaj Temple, Alandi", "Aga Khan Palace", "Bhakti Shakti Udyan, Nigdi"]),
    ("mit-ae-alandi", "MIT Academy of Engineering", "Alandi", "engineering", "https://www.maepune.com/",
     ["Sant Dnyaneshwar Maharaj Temple, Alandi", "Sant Tukaram Maharaj Temple, Dehu", "Bhakti Shakti Udyan, Nigdi"]),
    ("jspm-rscoe", "JSPM's Rajarshi Shahu College of Engineering", "Tathawade", "engineering", "https://www.jspmrscoe.edu.in/", NEAR_PIMPRI_CHINCHWAD),
    ("sinhgad-coe", "Sinhgad College of Engineering", "Vadgaon Budruk", "engineering", None,
     ["Sinhagad Fort", "Khadakwasla Dam", "Pune-Okayama Friendship Garden"]),
    ("bvcoe-pune", "Bharati Vidyapeeth College of Engineering", "Dhankawadi", "engineering", "https://bvucoepune.edu.in/", NEAR_SOUTH_PUNE),
    ("aissms-coe", "AISSMS College of Engineering", "Kennedy Road", "engineering", "https://www.aissmscoe.com/", NEAR_KENNEDY_ROAD),
    ("pccoe", "Pimpri Chinchwad College of Engineering", "Nigdi", "engineering", "https://www.pccoepune.com/", NEAR_PIMPRI_CHINCHWAD),
    ("modern-coe", "Modern College of Engineering", "Shivajinagar", "engineering", "https://www.moderncoe.edu.in/", NEAR_SHIVAJINAGAR),
    ("dypcoe-akurdi", "D.Y. Patil College of Engineering, Akurdi", "Akurdi", "engineering", "https://dypcoeakurdi.ac.in/", NEAR_PIMPRI_CHINCHWAD),
    ("vishwakarma-university", "Vishwakarma University", "Kondhwa", "university", "https://www.vupune.ac.in/", NEAR_KONDHWA),
    ("sppu", "Savitribai Phule Pune University", "Ganeshkhind", "university", "https://www.unipune.ac.in/", NEAR_GANESHKHIND),
    ("bharati-vidyapeeth-university", "Bharati Vidyapeeth (Deemed) University", "Dhankawadi", "university", "https://bvuniversity.edu.in/", NEAR_SOUTH_PUNE),
    ("mit-adt", "MIT Art, Design and Technology University", "Loni Kalbhor", "university", "https://mitadt.edu.in/",
     ["Theur Chintamani Ganpati Temple", "Empress Garden"]),
    ("aissms-ioit", "AISSMS Institute of Information Technology", "Kennedy Road", "engineering", "https://aissmsioit.org/", NEAR_KENNEDY_ROAD),
    ("dypiu", "D.Y. Patil International University", "Akurdi", "university", "https://dypiu.ac.in/", NEAR_PIMPRI_CHINCHWAD),
    ("siu", "Symbiosis International University", "Lavale", "university", "https://www.siu.edu.in/", NEAR_LAVALE),
    ("dypit-pimpri", "Dr. D. Y. Patil Institute of Technology", "Pimpri", "engineering", None, NEAR_PIMPRI_CHINCHWAD),
]

# (slug, naam, category)
# category: "history", "heritage", "nature", "hangout" ya "science"
_places = [
    ("shaniwar-wada", "Shaniwar Wada", "history"),
    ("aga-khan-palace", "Aga Khan Palace", "heritage"),
    ("vetal-tekdi", "Vetal Tekdi", "nature"),
    ("sinhagad-fort", "Sinhagad Fort", "history"),
    ("pataleshwar-cave-temple", "Pataleshwar Cave Temple", "heritage"),
    ("parvati-hill", "Parvati Hill", "nature"),
    ("pune-okayama-friendship-garden", "Pune-Okayama Friendship Garden", "nature"),
    ("dagdusheth-ganpati-temple", "Dagdusheth Halwai Ganpati Temple", "heritage"),
    ("raja-dinkar-kelkar-museum", "Raja Dinkar Kelkar Museum", "heritage"),
    ("osho-teerth-park", "Osho Teerth Park", "nature"),
    ("bund-garden", "Bund Garden", "nature"),
    ("khadakwasla-dam", "Khadakwasla Dam", "nature"),
    ("lal-mahal", "Lal Mahal", "history"),
    ("rajiv-gandhi-zoological-park", "Rajiv Gandhi Zoological Park", "nature"),
    ("pashan-lake", "Pashan Lake", "nature"),
    ("empress-garden", "Empress Garden", "nature"),
    ("chaturshringi-temple", "Chaturshringi Temple", "heritage"),
    ("sarasbaug", "Sarasbaug", "nature"),
    ("fc-road", "Fergusson College (FC) Road", "hangout"),
    ("mulshi-dam", "Mulshi Dam", "nature"),
    ("tamhini-ghat", "Tamhini Ghat", "nature"),
    ("alandi-dnyaneshwar-temple", "Sant Dnyaneshwar Maharaj Temple, Alandi", "heritage"),
    ("dehu-tukaram-temple", "Sant Tukaram Maharaj Temple, Dehu", "heritage"),
    ("bhakti-shakti-udyan", "Bhakti Shakti Udyan, Nigdi", "nature"),
    ("morya-gosavi-temple", "Morya Gosavi Temple, Chinchwad", "heritage"),
    ("pcmc-science-park", "Pimpri Chinchwad Science Park", "science"),
    ("theur-chintamani-temple", "Theur Chintamani Ganpati Temple", "heritage"),
]

# ---- neeche ka code mat chhedna ----
colleges = [
    {"slug": s, "name": n, "area": a, "type": t, "website": w, "nearby": near,
     "images": [COLLEGE_IMAGES[i % 3]]}
    for i, (s, n, a, t, w, near) in enumerate(_colleges)
]

places = [
    {"slug": s, "name": n, "category": c, "images": [PLACE_IMAGES.get(c, IMG_NATURE)]}
    for s, n, c in _places
]