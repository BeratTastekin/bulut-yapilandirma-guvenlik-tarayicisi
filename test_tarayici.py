import json
from tarayici import TEMEL, tara

with (TEMEL / "ornek_ayarlar.json").open(encoding="utf-8") as dosya:
    ayarlar = json.load(dosya)

assert len(tara(ayarlar)) == 6

ayarlar["mfa_aktif"] = True
assert len(tara(ayarlar)) == 5

ayarlar["bucket_herkese_acik"] = False
ayarlar["disk_sifreli"] = True
ayarlar["minimum_parola_uzunlugu"] = 12
ayarlar["genis_yetki"] = False
ayarlar["log_aktif"] = True
assert len(tara(ayarlar)) == 0

print("Üç test başarılı: 6, 5 ve 0 bulgu.")
