"""Writes the pages of the site into site/: python3 build.py"""
import html, json, re, shutil
from pathlib import Path

from ways import ways

here = Path(__file__).resolve().parent
site = here / "site"
# static/app-store-qr.svg holds the address without a country, which opens the store of the phone; it was made by tools/make-qr.swift of jubattapp-site.
STORE = {"en": "https://apps.apple.com/us/app/id6780309009", "fr": "https://apps.apple.com/fr/app/id6780309009"}
HOME = {
    "en": dict(
        title="Gobilago: learn anything, remember it forever", about="Gobilago asks a question, you answer from memory, and it chooses the day to ask you again.",
        h1="Learn anything. Remember it forever.", lead="Gobilago asks a question and you answer from memory. Then it chooses the day to ask you again.",
        get="Get it on the App Store", scan="Or scan this code.", under="Free, without ads.",
        asks=dict(title="You answer from memory", text="There is no multiple choice. You type, draw or point, and Gobilago checks. For a long answer, you say it, then compare."),
        days=dict(title="Each card comes back on the right day", text="Every time you know a card, the wait gets longer. When you miss it, it comes back soon. You open the app, and the day’s cards are there.",
                  caption="A card you know every time comes back after:", waits=[("1 day", 1), ("3 days", 3), ("8 days", 8), ("3 weeks", 22), ("2 months", 62), ("6 months", 180)]),
        make=dict(title="Make your own cards, or take ours", text="A card can hold words, a photo, a sound, a map or a drawing you mark yourself. You can share your collections and add those of others. To begin, there are 24 of ours, among them:",
                  names=["Capitals of the world", "Flags of the world", "First 300 Spanish words", "First 80 kanji", "Hiragana", "Bones of the hand", "Inside the eye", "Periodic table", "Constellations", "Intervals by ear", "Parts of a flower", "Sonnet 18"]),
        yours="It stays yours", points=["Everything is on your device and works without a network. You need no account to study. There is no advertising and no tracking.",
                                        "Studying, creating and adding collections are free, with no limit on cards. Premium adds sync between your devices, more published collections and a silver icon."],
        words=dict(where="Where is {a}?", touch="Touch it on the map.", which="Which country is this?", type="Type its name.", check="Check", show="Show me", next="Next",
                   right="Found. In the app, it would come back in a few days.", wrong="You touched {b}. In the app, this one would come back today.", shown="In the app, this one would come back today.", no="Not this one. Try again.")),
    "fr": dict(
        title="Gobilago : apprenez n’importe quoi, retenez-le pour de bon", about="Gobilago pose une question, vous répondez de mémoire, et il choisit le jour où il vous la reposera.",
        h1="Apprenez n’importe quoi. Retenez-le pour de bon.", lead="Gobilago pose une question et vous répondez de mémoire. Ensuite, il choisit le jour où il vous la reposera.",
        get="Voir sur l’App Store", scan="Ou scannez ce code.", under="Gratuit, sans publicité.",
        asks=dict(title="Vous répondez de mémoire", text="Il n’y a pas de choix multiple. Vous tapez, dessinez ou montrez, et Gobilago vérifie. Pour une longue réponse, vous la dites, puis vous comparez."),
        days=dict(title="Chaque carte revient le bon jour", text="Chaque fois que vous savez une carte, l’attente s’allonge. Quand vous la manquez, elle revient vite. Vous ouvrez l’app, et les cartes du jour sont là.",
                  caption="Une carte que vous savez à chaque fois revient après :", waits=[("1 jour", 1), ("3 jours", 3), ("8 jours", 8), ("3 semaines", 22), ("2 mois", 62), ("6 mois", 180)]),
        make=dict(title="Créez vos cartes, ou prenez les nôtres", text="Une carte peut contenir des mots, une photo, un son, une carte de géographie ou un dessin que vous annotez. Vous pouvez partager vos collections et ajouter celles des autres. Pour commencer, il y en a 24 de nous, dont :",
                  names=["Capitales du monde", "Drapeaux du monde", "Les 300 premiers mots espagnols", "Les 80 premiers kanji", "Hiragana", "Les os de la main", "L’intérieur de l’œil", "Tableau périodique", "Constellations", "Les intervalles à l’oreille", "Les parties d’une fleur", "Sonnet 18"]),
        yours="Tout reste à vous", points=["Tout est sur votre appareil et marche sans réseau. Pas besoin de compte pour étudier. Il n’y a ni publicité ni suivi.",
                                           "Étudier, créer et ajouter des collections est gratuit, sans limite de cartes. Premium ajoute la synchronisation entre vos appareils, plus de collections publiées et une icône argent."],
        words=dict(where="{a} : où est-ce ?", touch="Touchez le pays sur la carte.", which="Quel est ce pays ?", type="Tapez son nom.", check="Vérifier", show="Montrer", next="Suivant",
                   right="Trouvé. Dans l’app, il reviendrait dans quelques jours.", wrong="Vous avez touché : {b}. Dans l’app, celui-ci reviendrait aujourd’hui.", shown="Dans l’app, celui-ci reviendrait aujourd’hui.", no="Pas celui-ci. Essayez encore.")),
}
OTHERS = {"en": ("https://jubattapp.com/", "See other apps"), "fr": ("https://jubattapp.com/fr/", "Voir les autres apps")}
LINKS = {"en": [("support", "Support"), ("privacy", "Privacy"), ("terms", "Terms")], "fr": [("support", "Aide"), ("privacy", "Confidentialité"), ("terms", "Conditions")]}
MAP = json.loads((here / "text/africa.json").read_text())
LOGO = re.sub(r' fill="#\w+"', ' fill="currentColor"', (here / "text/gobilago.svg").read_text()).strip()


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"(?<![\w/])(contact@gobilago\.com)", r'<a href="mailto:\1">\1</a>', text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text).replace("'", "’")


def text_page(source):
    """The little of Markdown that our texts use: titles, paragraphs, lists and tables."""
    out = []
    for block in re.split(r"\n\s*\n", source.strip()):
        lines = block.split("\n")
        if m := re.match(r"(#+) (.+)", block): out.append(f"<h{len(m[1])}>{inline(m[2])}</h{len(m[1])}>")
        elif lines[0].startswith("- "): out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif lines[0].startswith("|"):
            rows = [[inline(c.strip()) for c in l.strip("|").split("|")] for l in lines]; head = rows[0]
            body = "".join("<tr>" + "".join(f'<td data-label="{head[i]}">{c}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows[2:])
            out.append("<table><thead><tr>" + "".join(f"<th>{c}</th>" for c in head) + f"</tr></thead><tbody>{body}</tbody></table>")
        else: out.append(f"<p>{inline(' '.join(lines))}</p>")
    return '<article class="text">' + "\n".join(out) + "</article>"


def home(language):
    t = HOME[language]; places = {p["id"]: p[language] for p in MAP["parts"]}
    words = html.escape(json.dumps(t["words"] | {"names": places}, ensure_ascii=False))
    paths = "".join(f'<path id="{p["id"]}" d="{p["d"]}"/>' for p in MAP["parts"])
    a, d, m = t["asks"], t["days"], t["make"]
    # The bars have the length of the wait, the last one being the whole width.
    waits = "".join(f'<li><span>{name}</span><i style="width:{max(0.6, days / d["waits"][-1][1] * 100):.1f}%"></i></li>' for name, days in d["waits"])
    names = "".join(f"<li>{n}</li>" for n in m["names"])
    return f'''<div class="first"><div><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p><div class="store"><div><a class="get" href="{STORE[language]}">{t["get"]}</a><p class="under">{t["under"]}</p></div><p class="scan"><img src="/app-store-qr.svg" width="88" height="88" alt=""><span>{t["scan"]}</span></p></div></div>
<div class="card" data-words="{words}"><div class="ask" aria-live="polite"><b></b><span></span></div><svg viewBox="{MAP["box"]}" aria-hidden="true">{paths}</svg><div class="answer"></div></div></div>
<section class="part"><div><h2>{a["title"]}</h2><p>{a["text"]}</p></div>{ways(language)}</section>
<section class="part"><div><h2>{d["title"]}</h2><p>{d["text"]}</p></div><div><p class="caption">{d["caption"]}</p><ol class="waits">{waits}</ol></div></section>
<section class="part"><div><h2>{m["title"]}</h2><p>{m["text"]}</p></div><ul class="names">{names}</ul></section>
<section class="part"><div><h2>{t["yours"]}</h2></div><div>{"".join(f"<p>{p}</p>" for p in t["points"])}</div></section>
<script src="/question.js"></script>
<script type="module" src="/ways.js"></script>'''


def page(language, name):
    other = "fr" if language == "en" else "en"; file = "" if name in ("index", "404") else name; at = {"en": f"/{file}", "fr": f"/fr/{file}"}
    if name == "index": title, about, body = HOME[language]["title"], HOME[language]["about"], home(language)
    else:
        source = (here / f"text/{name}.{language}.md").read_text(); title = source.split("\n")[0][2:] + " · Gobilago"; about = title; body = text_page(source)
    links = "".join(f'<a href="{"/fr" if language == "fr" else ""}/{n}">{t}</a>' for n, t in LINKS[language]); others, see = OTHERS[language]
    styles = '\n<link rel="stylesheet" href="/ways.css">' if name == "index" else ""
    return f'''<!doctype html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(about)}">
<meta name="google-site-verification" content="qR8DTsvWS8BrkJCethaHNGMido6K3hD4AxbYpsYUaEM">
<link rel="canonical" href="https://gobilago.com{at[language]}">
<link rel="alternate" hreflang="en" href="https://gobilago.com{at["en"]}">
<link rel="alternate" hreflang="fr" href="https://gobilago.com{at["fr"]}">
<link rel="alternate" hreflang="x-default" href="https://gobilago.com{at["en"]}">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-180.png">
<link rel="stylesheet" href="/site.css">{styles}
</head>
<body>
<header><a class="word" href="{"/fr/" if language == "fr" else "/"}">{LOGO}</a><nav><a href="{at[other]}" lang="{other}" hreflang="{other}">{"Français" if other == "fr" else "English"}</a></nav></header>
<main>
{body}
</main>
<footer><span>Gobilago</span>{links}<a href="mailto:contact@gobilago.com">contact@gobilago.com</a><a class="others" href="{others}">{see}</a></footer>
</body>
</html>
'''


shutil.copytree(here / "static", site, dirs_exist_ok=True)
for language, folder in (("en", site), ("fr", site / "fr")):
    folder.mkdir(exist_ok=True)
    for name in ("index", "support", "privacy", "terms"): (folder / f"{name}.html").write_text(page(language, name))
# Shown by Cloudflare for any address that does not exist.
(site / "404.html").write_text(page("en", "404"))
