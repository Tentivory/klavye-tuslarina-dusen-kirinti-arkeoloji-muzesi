#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Klavye Tuşlarına Düşen Kırıntı Arkeoloji Müzesi

Her tuş aralığı, Kültür Varlıklarını Koruma Kurulu Ek-Klavye
kararıyla tescilli sit alanıdır. Ekmek kırıntısı höyük, bisküvi
katman, kıl insan kalıntısı, silgi tozu volkanik küldür.

Gizli not (vitrin etiketinin arkasına yapışır, ışık düşmez):
# tabakayı kim yazar vitrini o kurar
"""

from __future__ import annotations

import argparse
import hashlib
import random
import sys
from datetime import datetime

ENVANTER = {
    "ekmek": {
        "madde": "KKK-K/1",
        "olay": "Tuş aralığına ekmek kırıntısı düşmesi",
        "tescil": "Höyük. Erken Kahvaltı Dönemi.",
        "karar": "Kazı durdurulur. Fırça yerine üfleme yasaktır.",
        "tanik": "Space tuşu (en geniş plaza, en çok yağma)",
    },
    "biskuvi": {
        "madde": "KKK-K/2",
        "olay": "Bisküvi parçasının F ve J tümseklerine oturması",
        "tescil": "Katman. Orta Çay Molası.",
        "karar": "Parça yerinde korunur; yalamak tescil suçudur.",
        "tanik": "F tümseği (kör kullanıcının tapınağı)",
    },
    "kil": {
        "madde": "KKK-K/3",
        "olay": "Tüylü bir kılın Ctrl ile Alt arasına saplanması",
        "tescil": "İnsan kalıntısı. Muhtemel yazıcı.",
        "karar": "DNA analizi yerine üfleme raporu yeterlidir.",
        "tanik": "Caps Lock ışığı (yanıkken resmi, sönükken özel)",
    },
    "silgi": {
        "madde": "KKK-K/4",
        "olay": "Silgi tozunun sayı tuşlarına yağması",
        "tescil": "Volkanik kül. Geç Silme Çağı.",
        "karar": "Numpad sit alanı ilan edilir; hesap yapmak yasaktır.",
        "tanik": "Num Lock (her zaman yanlış anda açık kalır)",
    },
    "cikolata": {
        "madde": "KKK-K/5",
        "olay": "Erimiş çikolatanın Shift'e yapışması",
        "tescil": "Katkı maddeli amber. Büyük Ara Öğün.",
        "karar": "Tuş sökülemez; yapışkan koruyucu tabakadır.",
        "tanik": "Sol Shift (her zaman daha çok acı çeker)",
    },
    "tup": {
        "madde": "KKK-K/6",
        "olay": "Tırnak ucunun Esc'nin altına kırılıp düşmesi",
        "tescil": "Kemik alet. Kaçış Kültürü.",
        "karar": "Esc artık çıkış değil, vitrin numarasıdır.",
        "tanik": "Esc tuşu (hiçbir şeyi iptal etmez, her şeyi saklar)",
    },
    "toz": {
        "madde": "KKK-K/7",
        "olay": "Haftalardır silinmeyen gri tozun Enter'da birikmesi",
        "tescil": "Kültürel dolgu. Geç Bürokrasi.",
        "karar": "Enter'a basmak kazı ruhsatı olmadan yasaktır.",
        "tanik": "Enter (kararı onaylar, tozu onaylamaz)",
    },
}

MUZE_MUDURLERI = [
    "Başarkeolog Space",
    "Vitrin Bekçisi Caps Lock",
    "Kazı Heyeti Başkanı Esc",
    "Restoratör Shift",
    "Envanter Memuru F Tümseği",
]


def saglama(metin: str) -> str:
    return hashlib.sha256(metin.encode("utf-8")).hexdigest()[:16]


def karar(anahtar: str) -> str:
    p = ENVANTER[anahtar]
    now = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    no = f"MUZE-KL-{datetime.now().year}-{random.randint(1000, 9999)}"
    mudur = random.choice(MUZE_MUDURLERI)
    govde = "\n".join(
        [
            "=" * 64,
            "  KLAVYE TUŞLARINA DÜŞEN KIRINTI",
            "  ARKEOLOJİ MÜZESİ — KAZI RAPORU",
            "=" * 64,
            f"Envanter No : {no}",
            f"Tarih       : {now}",
            f"Müdür      : {mudur}",
            f"Madde       : {p['madde']}",
            f"Olay        : {p['olay']}",
            f"Tanık       : {p['tanik']}",
            f"Tescil      : {p['tescil']}",
            f"Karar       : {p['karar']}",
            f"Sağlama     : {saglama(no + now + anahtar)}",
            "=" * 64,
            "Karar kesindir. Temyiz ancak tuş sökülerek yapılır; sökmek yasaktır.",
        ]
    )
    return govde


def listele() -> str:
    satirlar = ["Tescilli buluntular:", ""]
    for k, v in ENVANTER.items():
        satirlar.append(f"  {k:10}  {v['madde']:8}  {v['olay']}")
    satirlar.append("")
    satirlar.append("Kullanım: python3 muze.py <buluntu>")
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Klavye tuşlarına düşen kırıntıları resmi arkeolojik eser ilan eder."
    )
    parser.add_argument(
        "buluntu",
        nargs="?",
        help="ekmek | biskuvi | kil | silgi | cikolata | tup | toz",
    )
    parser.add_argument("--liste", action="store_true", help="Tescilli buluntuları listeler")
    args = parser.parse_args(argv)

    if args.liste or not args.buluntu:
        print(listele())
        return 0
    if args.buluntu not in ENVANTER:
        print(f"Bilinmeyen buluntu: {args.buluntu}\n", file=sys.stderr)
        print(listele())
        return 2
    print(karar(args.buluntu))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
