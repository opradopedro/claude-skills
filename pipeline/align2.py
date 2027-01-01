"""Alinhamento roteiro x narracao.

align(): ALINHAMENTO FORCADO (pipeline/sincronia.py, wav2vec2 MMS_FA, CPU, gratis): o inicio de cada palavra vem do
audio, com ~20 ms de erro. REGRA do Pedro (30/10): legenda nunca atrasada nem antes da voz, entao e o unico jeito
de cronometrar legenda. align_estimado() e o metodo antigo (pausas + silabas), so para diagnostico."""
import re, subprocess

SPOKEN = {"Obbe": "ó be", "Vermeij": "ver mêi", "Digital": "dí dji tal", "Foundry": "fáun dri", "Clifford": "clí ford", "Dailly": "dêi li", "George": "djórdj", "Richardson": "rí tchard son", "York": "iórc", "S": "ésse", "Full": "fúl", "SSDs": "ésse ésse dês", "CribCrash": "crib créch", "Airbnb": "ér bi en bi", "Little": "lí tol", "Jai": "djêi", "White": "uáit", "Kordell": "cór del", "Morph": "mórf", "Clearblue": "clír blu", "Series": "sí ris", "X": "équis", "Jurassic": "dju rá sic", "Park": "párk", "Montagne": "mon tá nhe", "XL": "xis éle", "Millport": "míl port", "Crawler": "cró ler", "Nancy": "nén si", "Manifest": "má ni fest", "Canyon": "ké nion", "Air": "ér", "Jordan": "djór dan", "Boobie": "bú bi", "Ike": "áic", "Mike": "máic", "Forbs": "fórbs", "Platypus": "plé ti pus", "Niko": "ní co", "Liberty": "lí ber ti", "Kotaku": "co tá cu", "Kyle": "cáil", "Thrax": "tréx", "Starfish": "stár fich", "Island": "ái lend", "Mill": "míl", "Rodgers": "ró djers", "Ranch": "réntch", "Largo": "lár go", "Cedar": "cí dar", "Jason": "djêi son", "Haymarket": "rei már quet", "Big": "bíg", "House": "ráus", "Storage": "stó redj", "easter": "ís ter", "egg": "ég", "Anna": "ána", "Paulina": "pau lí na", "Fuentes": "fu ên tes", "Camila": "ca mí la", "Leonida": "le o ní da", "HD": "agá dê", "Max": "mécs", "Verstappen": "vérs ta pen", "McLaren": "mec lá ren", "pole": "pôul", "Vegas": "vê gas", "PlayMyPS5": "plei mai pe esse cinco", "lag": "lég", "Rob": "róbi", "Nelson": "nél son", "North": "nórf", "Games": "guêims", "Wade": "uêid", "Floyd": "flóid", "Trevor": "tré vor", "Franklin": "frén clin", "Michael": "mái quel", "Final": "fái nal", "Act": "éct", "Sabii": "sá bi", "Garcia": "gar cí a", "Cyberpunk": "sái ber pank", "Igor": "í gor", "Sarzynski": "sar jín ski", "CD": "ci di", "Projekt": "pró ject", "NPC": "ene pe cê", "Lento": "lén to", "sniper": "snái per", "Arion": "á rion", "Kurtaj": "cúr tadj", "Discord": "dís cord", "Telegram": "té le grém", "Touch": "tátch", "Go": "gôu", "Offset": "óf set", "Latto": "lá tou", "Kodak": "cô dac", "Black": "blék", "deluxe": "de lúx", "Quick": "cuíc", "Resume": "ri ziúm", "hertz": "hérts", "Vintage": "vín tedj", "Vice": "váis", "City": "ci ti", "Stanier": "sta ni er", "Ocean": "ô xan", "Beach": "bítch", "Tommy": "tó mi", "Vercetti": "ver tché ti", "DLC": "dê ele cê", "Rockstar": "róc star", "Metacritic": "mé ta crí tic", "Zelda": "zél da", "remake": "ri mêik", "youtuber": "iu tú ber", "Nintendo": "nin tén do", "Ocarina": "ó ca ri na", "Time": "táim", "IGN": "i gê ene", "Game": "guêim", "Informer": "in fór mer", "fps": "efe pe esse", "Roger": "ró djer", "Clark": "clárk", "Arthur": "ár tur", "Morgan": "mór gan", "Red": "réd", "Dead": "déd", "Twitch": "tuítch", "YouTube": "iu túbi", "Gregory": "gré gori", "Johnson": "djón son", "Key": "qui", "West": "uést", "Cayo": "cáio", "Perico": "pé ri co", "Online": "on lain", "Andreas": "an drê as", "Devolver": "di vól ver", "Make": "mêik", "Room": "rum", "Volvy": "vól vi", "Volvy's": "vól vis", "Adventure": "ad vén tcher", "indie": "ín di", "KFC": "cá efe cê", "Ann": "én", "Alibi": "é li bai", "Store": "stór", "Pro": "pró", "ray": "rei", "tracing": "trei cin", "Travis": "tré vis", "Scott": "scót", "Cardi": "cár di", "B": "bi", "Don": "dom", "Toliver": "tó li ver", "Justice": "jás tiss", "PlayStation": "plei stei xon", "GTA 6": "ge te a seis", "revista LOVE": "revista lov", "PS5": "pe esse cinco", "GTA": "ge te a", "6": "seis", "19": "dezenove", "Xbox": "equis box", "Tennessee": "té ne ssi", "Fits": "fíts", "look": "lúc", "Ratface": "rét feiss", "Ratman": "rét man", "Diddler": "díd ler", "Marbelle": "mar bél", "Belville": "bél vil", "Batman": "bét man", "Robin": "ró bin", "BuckMe": "bác mi", "Witcher": "uí tcher", "Manni": "má ni", "Perez": "pé res", "Miami": "mai a mi", "Awards": "a uórds", "Los": "lós", "Santos": "sân tos", "Reddit": "ré dit", "GTA 5": "ge te a cinco", "5": "cinco", "PC": "pê cê", 
          "TV": "te ve", "PC": "pe ce", "LOVE": "lov", "14.10": "quatorze ponto dez", "13.60": "treze ponto sessenta",
          "19/11": "dezenove de novembro", "Patriot": "pei tri ot", "Pisswasser": "pis va ser",
          "GTA 5": "ge te a cinco", "GTA 4": "ge te a quatro", "4": "quatro", "5": "cinco", "PS": "pe esse", "Plus": "plas", "IA": "i a", "Obbe": "obe", "TikTok": "tique toque", "Jack": "jéque", "Vermeij": "ver mei",
          "Zelnick": "zel nik", "Strauss": "strauss", "Journal": "djornal", "Street": "strit", "Wall": "uol", "Take-Two": "teik tu", "TakeTwo": "teik tu",
          "NBA": "ene be a", "2K27": "dois ca vinte e sete", "2K": "dois ca", "Burger": "bãr guer", "Shot": "xót", "Macca": "maca", "Sahara": "saara", "Valorant": "vá lo rant", "Kick": "quíque", "spoiler": "spói ler", "IShowSpeed": "ai xou spid", "Speed": "spid", "Bobby": "bóbi", "Lee": "li", "Andre": "ân dre", "Ye": "iê", "GTA 7": "ge te a sete", "7": "sete", "Eddie": "é di", "Martinez": "mar tí nez", "Andrés": "an drés", "León": "le ôn", "Megamundo": "mega mundo", "Lucia": "lu ci a", "SixM": "síx em", "FiveM": "fáiv em", "RP": "érre pê", "Tex2": "téx dois"}


def syl(word):
    w = re.sub(r"[^\w/. ]", "", word)
    sp = SPOKEN.get(w, w)
    sp = re.sub(r"\d+", lambda m: "xa" * len(m.group()), sp)
    n = len(re.findall(r"[aeiouáéíóúâêôãõày]+", sp.lower()))
    return max(n, 1)


def silences(audio, d=0.12):
    out = subprocess.run(["ffmpeg", "-i", audio, "-af", f"silencedetect=n=-35dB:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                           "-of", "csv=p=0", audio]).strip())
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    sil = list(zip(ss, se + [total] * (len(ss) - len(se))))
    return sil, total


def dp_bounds(phrases, pw, inner, start, end, speech_len):
    """Escolhe em que pausa cai cada fim de frase (programação dinâmica): o ritmo (sílabas/s) de cada trecho
    entre pausas usadas deve ficar perto do ritmo médio, pausa longa não usada custa caro e fim de frase
    forte (. ? ! :) sem pausa também. Antes era guloso e, com muita vírgula, empurrava o fim da legenda."""
    import math
    n, m = len(phrases), len(inner)
    if n < 2:
        return []
    rate = sum(pw) / max(speech_len(start, end), 0.1)
    strong = [bool(re.search(r"[.:?!]$", p[-1])) for p in phrases]
    cum = [0]
    for w in pw:
        cum.append(cum[-1] + w)

    def seg_cost(i0, i1, t0, t1):  # frases i0..i1-1 entre os instantes t0 e t1
        d = speech_len(t0, t1)
        if d <= 0.05:
            return 1e6
        syl_ = cum[i1] - cum[i0]
        dev = math.log((syl_ / d) / rate)
        skipped = sum(4 * max(0, (q1 - q0) - 0.15) for q0, q1 in inner if t0 < q0 and q1 < t1)
        soft = sum(0.6 if strong[k] else 0.2 for k in range(i0, i1 - 1))
        return syl_ * dev * dev * 0.5 + skipped + soft

    pts = [(start, start)] + inner + [(end, end)]
    INF = float("inf")
    best = {(0, 0): (0.0, None)}  # (frases consumidas, índice da pausa) -> custo, anterior
    for i in range(0, n):
        for j in range(0, m + 1):
            if (i, j) not in best:
                continue
            c0 = best[(i, j)][0]
            t0 = pts[j][1]
            for i1 in range(i + 1, n + 1):
                js = [m + 1] if i1 == n else range(j + 1, m + 1)
                for j1 in js:
                    t1 = pts[j1][0]
                    if t1 <= t0:
                        continue
                    c = c0 + seg_cost(i, i1, t0, t1)
                    if c < best.get((i1, j1), (INF,))[0]:
                        best[(i1, j1)] = (c, (i, j))
    key, chain = (n, m + 1), []
    while key and key in best and best[key][1] is not None:
        prev = best[key][1]
        chain.append((prev, key))
        key = prev
    chain.reverse()
    bounds = []
    for (i0, j0), (i1, j1) in chain:
        t0, t1 = pts[j0][1], pts[j1][0]
        L, tot, acc = speech_len(t0, t1), cum[i1] - cum[i0], 0
        for k in range(i0, i1 - 1):  # fins de frase sem pausa: interpola pelo número de sílabas
            acc += pw[k]
            x, t = L * acc / tot, t0
            for q0, q1 in [q for q in inner if t0 < q[0] < t1] + [(t1, t1)]:
                if x <= q0 - t:
                    t = t + x; break
                x -= q0 - t; t = q1
            bounds.append((t, t))
        if i1 < n:
            bounds.append(pts[j1])
    return bounds


def align_estimado(audio, text, merge):
    sil, total = silences(audio)
    start = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    end = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    inner = [(a, b) for a, b in sil if a > start + 0.05 and b < end - 0.05]
    merge = dict(merge, **{"GTA 6": "GTA 6", "revista LOVE": "revista LOVE"})
    for k, v in merge.items():
        text = text.replace(k, v.replace(" ", "§"))
    words = [w.replace("§", " ") for w in text.split()]
    # frases
    phrases, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.,:;?!]$", w):
            phrases.append(cur); cur = []
    if cur:
        phrases.append(cur)
    pw = [sum(syl(x) for x in p) for p in phrases]

    def speech_len(a, b):
        return (b - a) - sum(max(0, min(b, s1) - max(a, s0)) for s0, s1 in inner)

    bounds = dp_bounds(phrases, pw, inner, start, end, speech_len)
    res = []
    seg_start = start
    for i, p in enumerate(phrases):
        seg_end = bounds[i][0] if i < len(bounds) else end
        L = speech_len(seg_start, seg_end)
        ws = [syl(x) for x in p]
        tot, acc = sum(ws), 0

        def at(x, a=seg_start, b=seg_end):
            t = a
            for s0, s1 in [s for s in inner if a < s[0] < b] + [(b, b)]:
                if x <= s0 - t:
                    return t + x
                x -= s0 - t; t = s1
            return b
        for w, k in zip(p, ws):
            s = at(L * acc / tot); acc += k; e = at(L * acc / tot)
            res.append((w, s, e))
        seg_start = bounds[i][1] if i < len(bounds) else end
    return res


def falado(display, merge):
    """Como a narracao fala o token da tela (ex.: "GTA 6," -> "ge te a seis")."""
    inv = {v: k for k, v in merge.items()}
    nu = re.sub(r"[^\w/. $]+$", "", display).rstrip(".")
    sp = inv.get(nu, nu)
    return SPOKEN.get(sp, " ".join(SPOKEN.get(t, t) for t in sp.split()))


def align(audio, text, merge):
    """[(palavra da tela, inicio, fim)] pelo alinhamento forcado do audio (mesmos tokens do align_estimado)."""
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import sincronia
    merge = dict(merge, **{"GTA 6": "GTA 6", "revista LOVE": "revista LOVE"})
    for k, v in merge.items():
        text = text.replace(k, v.replace(" ", "§"))
    words = [w.replace("§", " ") for w in text.split()]
    al = sincronia.alinhar(audio, [falado(w, merge) for w in words], "pt")
    return [(w, a, b) for w, (a, b) in zip(words, al)]
