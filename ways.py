"""The five questions that answer themselves on the home page. Their last picture is what the HTML says; static/ways.css plays them."""
FLOWER = dict(stem="M192 262C190 310 188 350 186 396H206C206 350 207 310 208 262Z", leaf="M206 372C240 300 318 298 356 318C330 364 262 390 206 380Z",
              petal="M190 236C130 226 62 176 60 92C106 84 160 122 178 190ZM210 236C270 226 338 176 340 92C294 84 240 122 222 190Z",
              sepal="M200 262C170 262 134 246 118 216C150 214 178 226 200 250C222 226 250 214 282 216C266 246 230 262 200 262Z",
              ovary="M200 246C180 246 176 220 186 202H214C224 220 220 246 200 246Z", style="M194 202V110H206V202Z",
              filament="M184 206C176 170 160 140 148 126L154 121C170 138 184 168 191 204ZM216 206C224 170 240 140 252 126L246 121C230 138 216 168 209 204Z",
              anther="M136 128C130 112 142 100 156 104C166 112 160 128 150 132ZM264 128C270 112 258 100 244 104C234 112 240 128 250 132Z",
              stigma="M180 110C180 92 220 92 220 110C214 118 186 118 180 110Z")
# 木, in the order and the direction in which it is written. Drawn for this page.
TREE = ["M16 36H84", "M50 10V92", "M49 37C42 54 29 69 13 78", "M51 37C58 54 71 69 87 78"]

WAYS = {
    "en": dict(names=["Type", "Draw", "Point", "Listen", "Say"], pause="Pause", play="Play", right="Right", back="Back {}",
               type=("to eat", "in Spanish", "comer", "in 3 days"), draw=("tree", "in Japanese, stroke by stroke", "tomorrow"), point=("Stigma", "Touch it in the flower.", "in 8 days"),
               listen=("Two notes", "Name the interval.", "Perfect fifth", "in 3 weeks"),
               say=("Shall I compare thee to a summer’s day?", "Say the next line, then compare.", "Thou art more lovely and more temperate:", "Got it", "in 2 months")),
    "fr": dict(names=["Taper", "Dessiner", "Montrer", "Écouter", "Dire"], pause="Pause", play="Lecture", right="Trouvé", back="Revient {}",
               type=("manger", "en espagnol", "comer", "dans 3 jours"), draw=("arbre", "en japonais, trait par trait", "demain"), point=("Stigmate", "Touchez-le dans la fleur.", "dans 8 jours"),
               listen=("Deux notes", "Nommez l’intervalle.", "Quinte juste", "dans 3 semaines"),
               say=("Demain, dès l’aube, à l’heure où blanchit la campagne,", "Dites le vers suivant, puis comparez.", "Je partirai. Vois-tu, je sais que tu m’attends.", "Trouvé", "dans 2 mois")),
}


def steps(parts, start, gap, between=""):
    """Each part comes after the one before, in seconds."""
    return between.join(f'<i style="--at:{start + n * gap:.2f}s">{part}</i>' for n, part in enumerate(parts))


def typed(text, start): return f'<div class="field">{steps(text.replace(" ", chr(160)), start, 0.13)}<b></b></div>'


def ways(language):
    t = WAYS[language]; turns = zip(("type", "draw", "point", "listen", "say"), t["names"])

    def card(name, middle, days, at, verdict=t["right"]):
        ask, how = t[name][:2]
        return f'''<div class="way {name}"><p class="asks"><b>{ask}</b><span>{how}</span></p><div class="does">{middle}</div>
<p class="ends" style="--at:{at}s"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10.5L8 15.5L17 5" pathLength="1"/></svg><b>{verdict}</b><span>{t["back"].format(days)}</span></p></div>'''

    strokes = "".join(f'<path d="{d}" pathLength="1" style="--at:{0.9 + n * 0.75:.2f}s"/>' for n, d in enumerate(TREE))
    flower = "".join(f'<path class="{name}" d="{d}"/>' for name, d in FLOWER.items())
    notes = '<svg class="notes" viewBox="0 0 200 90" aria-hidden="true"><path d="M10 70H190M10 20H190"/><circle cx="60" cy="70" r="11" style="--at:.5s"/><circle cx="140" cy="20" r="11" style="--at:1.2s"/></svg>'
    cards = [card("type", typed(t["type"][2], 1.2), t["type"][3], 2.4),
             card("draw", f'<svg class="square" viewBox="0 0 100 100" aria-hidden="true"><path class="guide" d="M50 0V100M0 50H100"/>{strokes}</svg>', t["draw"][2], 4.2),
             card("point", f'<svg class="flower" viewBox="40 76 320 200" aria-hidden="true">{flower}<circle class="finger" cx="200" cy="106" r="15"/></svg>', t["point"][2], 2.9),
             card("listen", notes + typed(t["listen"][2], 2.4), t["listen"][3], 4.4),
             card("say", f'<p class="line">{steps(t["say"][2].split(" "), 1.6, 0.32, " ")}</p>', t["say"][4], 4.6, t["say"][3])]
    names = "".join(f'<button type="button" class="{name}">{word}</button>' for name, word in turns)
    return f'''<div class="ways"><div class="stage">{"".join(cards)}</div>
<div class="turns">{names}<button type="button" class="hold" aria-label="{t["pause"]}" data-pause="{t["pause"]}" data-play="{t["play"]}"></button></div></div>'''
