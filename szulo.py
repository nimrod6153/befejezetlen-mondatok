from browser import document #type: ignore
from browser.timer import set_timeout # type: ignore
import random

print("Created by Nimród Mezőfi")

szovegek = [
    "Mostanában gyakran érzem azt, hogy…",
    "A legnehezebben megfogalmazható érzésem jelenleg…",
    "Akkor érzem magam igazán önmagamnak, amikor…",
    "Az a helyzet, amelytől leginkább szorongok…",
    "Magamban a legjobban azt értékelem, hogy…",
    "Azt vettem észre magamon, hogy egyre inkább…",
    "A legnagyobb kihívás számomra mostanában…",
    "Szeretném magamban fejleszteni azt, hogy…",
    "Másokkal kapcsolatban gyakran azt érzem, hogy…",
    "A kapcsolataimban azt szeretném, ha…",
    "Legnehezebben akkor állítok határt, amikor…",
    "Akkor érzem magam megbecsülve, amikor…",
    "Gyerekkoromból az a minta maradt velem, hogy…",
    "A családomból hozom azt a szokást, hogy…",
    "Észrevettem, hogy bizonyos helyzetekben ugyanúgy reagálok, mint…",
    "Arra vágyom, hogy…",
    "Amire most a leginkább szükségem lenne…",
    "Akkor érzem, hogy haladok az utamon, amikor…",
    "A legfontosabb változás, amit szeretnék az életemben…",
    "Amikor nehéz döntést hozok, általában…",
    "A legnagyobb félelmem a változással kapcsolatban…",
    "Akkor érzem magam hatékonynak, amikor…",
    "A döntéseimet leginkább az befolyásolja, hogy…",
    "Apám gyakran mondta, hogy…",
    "Ha változtathatnék az életemen…",
    "Ha lenne 3 kívánságom:",
    "Ha változtathatnék önmagamon…"
]

szinek = [
    "#eccf5b", "#69df1f", "#837fef", "#eb2d2d", "#8ae8fd",
    "#f365dc", "#2ae2d3", "#5162f6", "#5b91ee", "#f17d5d",
    "#37ea00", "#c75d5d", "#5bec9f", "#f7e7a9", "#e16d1be3",
    "#20a546", "#6b649c", "#d88acf", "#ff46e0", "#ec605b",
    "#e5ec5b", "#a9b821", "#2eff7e", "#5bb4ec", "#f5b3b3",
    "#f5503e"
]


document["cardText"].text = "Lapozz!"

kartya = document["currentCard"]

def eredmeny():
    veletlen_szam = random.randint(0, len(szovegek) - 1)
    veletlen_szin = random.randint(0,len(szinek) -1)
    if veletlen_szin == 0:
        kartya.style.background = szinek[veletlen_szin]
    if veletlen_szam == 0:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)
        
    if veletlen_szin == 1:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 1:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 2:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 2:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 3:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 3:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 4:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 4:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 5:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 5:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 6:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 6:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)
        
    if veletlen_szin == 7:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 7:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 8:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 8:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 9:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 9:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 10:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 10:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 11:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 11:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 12:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 12:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 13:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 13:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 14:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 14:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 15:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 15:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 16:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 16:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 17:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 17:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 18:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 18:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 19:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 19:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 20:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 20:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 21:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 21:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 22:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 22:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 23:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 23:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)
         
    if veletlen_szin == 24:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 24:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 25:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 25:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)

    if veletlen_szin == 26:
        kartya.style.background = szinek[veletlen_szin]
    elif veletlen_szam == 26:
        document["cardText"].text = szovegek[veletlen_szam]
        szovegek.pop(veletlen_szam)


def kattintas(ev):
    # 1.5 mp múlva írjuk ki az eredményt
    set_timeout(eredmeny, 10)
    if len(szovegek) == 0:
        kartya.style.background = random.choice(szinek)
        document["cardText"].text = "Vége"
        
# a Python gomb-eseményt hozzákötjük a gombhoz
document["flipBtn"].bind("click", kattintas)
