"""
Ana sayfa 'Gunun One Cikanlari' verisi.

Bugunun surprizlerini (6+ gol ve IY/MS, gecmis orneklerle) secer ve
data/oneCikanlar.json dosyasina yazar. Site bu dosyayi main dalindan okur;
canli-kayit dali ve Telegram gerekmez. Bot elle calistirildiginda data/
klasoruyle birlikte push edilir.

Kullanim:  python otomasyon/one_cikanlar.py
"""
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import tahmin_oncesi  # noqa: E402

CIKTI = Path(__file__).resolve().parent.parent / "data" / "oneCikanlar.json"


def main():
    gun = dt.date.today()
    sur = tahmin_oncesi.surprizleri_hazirla(gun)
    veri = {"tarih": f"{gun:%d.%m.%Y}", "surpriz": sur}
    CIKTI.parent.mkdir(parents=True, exist_ok=True)
    CIKTI.write_text(json.dumps(veri, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[one-cikanlar] {CIKTI.name}: 6+ gol {len(sur['alti'])}, IY/MS {len(sur['iyms'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
