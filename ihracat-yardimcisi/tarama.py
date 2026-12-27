"""Kullanim: tarama.py HS,HS eski_yil yeni_yil cikti.csv

BM Comtrade ucretsiz onizleme. Disariya yalniz HS kodu ve yil gider.
Alinan veri 30 gun gecici klasorde tutulur; yarida kalan tarama kaldigi yerden surer.
"""
import csv, hashlib, json, os, re, sys, tempfile, time, urllib.error, urllib.request

ONBELLEK = os.path.join(tempfile.gettempdir(), 'ihracat-yardimcisi')
GRUP = {97, 975, 899}  # AB, ASEAN, 'Areas, nes': ulke degil, cift sayim olur
TR = 792


def get(u):
    f = os.path.join(ONBELLEK, hashlib.sha256(u.encode()).hexdigest() + '.json')
    if os.path.exists(f) and time.time() - os.path.getmtime(f) < 30 * 86400:
        with open(f, encoding='utf-8') as h:
            return json.load(h)
    for i in range(4):
        try:
            with urllib.request.urlopen(u, timeout=60) as r:
                d = json.load(r)
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                sys.exit(f'Sunucu istegi reddetti (HTTP {e.code}).')
        except (OSError, ValueError):
            pass
        print('Sunucu yanit vermedi, bekleniyor...', file=sys.stderr)
        time.sleep(8 * (i + 1))
    else:
        sys.exit('Veri alinamadi. Ayni komutu sonra tekrar calistirin; alinanlar saklandi.')
    os.makedirs(ONBELLEK, exist_ok=True)
    with open(f + '.tmp', 'w', encoding='utf-8') as h:
        json.dump(d, h)
    os.replace(f + '.tmp', f)
    time.sleep(3)  # ucretsiz servisi yormamak icin
    return d


def main(a):
    if len(a) != 4:
        sys.exit(__doc__)
    codes, y1, y2, out = sorted(set(a[0].split(','))), a[1], a[2], a[3]
    if not all(re.fullmatch(r'[0-9]{4}|[0-9]{6}', c) for c in codes):
        sys.exit('HS kodlari 4 veya 6 haneli olmali, virgulle ayrilmali.')
    if any(b != c and b.startswith(c) for b in codes for c in codes):
        sys.exit('Bir kod digerinin alt kodu; ayni mal iki kez sayilir.')
    if not (re.fullmatch('[0-9]{4}', y1) and re.fullmatch('[0-9]{4}', y2) and y1 < y2):
        sys.exit('Yillar eski,yeni sirasiyla 4 haneli olmali.')
    if os.path.exists(out):
        sys.exit(f'{out} zaten var; ustune yazilmadi.')
    ref = 'https://comtradeapi.un.org/files/v1/app/reference/'
    names = {r['id']: r['text'] for f in ('Reporters.json', 'partnerAreas.json') for r in get(ref + f)['results']}
    T, K = {}, {}  # (ulke, olcu, yil) -> USD; (ulke, yil) -> bildirilen kodlar
    for n, code in enumerate(codes, 1):
        for y in (y1, y2):
            for imp, q in ((True, 'flowCode=M&partnerCode=0,792'), (False, 'flowCode=X&reporterCode=792')):
                d = get('https://comtradeapi.un.org/public/v1/preview/C/A/HS'
                        f'?period={y}&cmdCode={code}&{q}&partner2Code=0&customsCode=C00&motCode=0').get('data') or []
                if len(d) >= 500:
                    sys.exit(f'{code} {y}: 500 satir siniri doldu, sonuc eksik olurdu.')
                for r in d:
                    c = r['reporterCode'] if imp else r['partnerCode']
                    if c in GRUP or c in (0, TR) or r['primaryValue'] is None:
                        continue
                    m = 'ayna' if not imp else 'toplam' if r['partnerCode'] == 0 else 'tr'
                    T[c, m, y] = T.get((c, m, y), 0) + r['primaryValue']
                    if m == 'toplam':
                        K.setdefault((c, y), set()).add(code)
        print(f'{n}/{len(codes)} kod tamam', file=sys.stderr)
    if not T:
        sys.exit('Veri yok: HS kodlarini ve yillari kontrol edin.')
    cols = [(m, y) for m in ('toplam', 'tr', 'ayna') for y in (y1, y2)]
    rows = []
    for c in {k[0] for k in T}:
        a, b = K.get((c, y1), set()), K.get((c, y2), set())
        note = 'Ithalat bildirimi yok' if not (a or b) else '' if a == b else 'Iki yilin kodlari farkli; buyume hesaplamayin'
        rows.append([names.get(c, c)] + [round(T[c, m, y]) if (c, m, y) in T else '' for m, y in cols] + [note])
    rows.sort(key=lambda r: (-(r[2] or r[6] or 0), str(r[0])))
    with open(out, 'x', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['Ülke', f'Toplam ithalat {y1} $', f'Toplam ithalat {y2} $', f"Türkiye'den {y1} $", f"Türkiye'den {y2} $",
                    f'TR ihracat bildirimi {y1} $', f'TR ihracat bildirimi {y2} $', 'Uyarı'])
        w.writerows(rows)
    print(len(rows), 'ulke yazildi')


if __name__ == '__main__':
    main(sys.argv[1:])
