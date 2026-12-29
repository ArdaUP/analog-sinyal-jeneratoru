"""İki veri dosyasını çevrimdışı rehbere göm."""
import json
from pathlib import Path


def main():
    klasor = Path(__file__).resolve().parent
    sablon = (klasor / "sablon.html").read_text(encoding="utf-8")
    yer = "__REHBER_VERISI__"
    if sablon.count(yer) != 1:
        raise ValueError("Şablonda tek veri yer tutucusu olmalı.")
    veri = {
        ad: json.loads((klasor / (ad + ".json")).read_text(encoding="utf-8"))
        for ad in ("yerlesim", "icerik")
    }
    # HTML ayrıştırıcısı JSON dizgilerindeki kapanış etiketlerini de tanır.
    gomulu = json.dumps(veri, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    (klasor / "Breadboard_3D.html").write_text(
        sablon.replace(yer, gomulu), encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
