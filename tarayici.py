import json
from pathlib import Path

TEMEL = Path(__file__).resolve().parent


def tara(ayarlar):
    # Her hatalı ayar için listeye bir bulgu eklenir.
    bulgular = []

    def ekle(kural, seviye, oneri):
        bulgular.append({"kural": kural, "severity": seviye, "oneri": oneri})

    if ayarlar["bucket_herkese_acik"]:
        ekle("Bucket herkese açık", "Critical", "Herkese açık erişimi kapat.")
    if not ayarlar["mfa_aktif"]:
        ekle("MFA kapalı", "High", "Çok faktörlü doğrulamayı aç.")
    if not ayarlar["disk_sifreli"]:
        ekle("Disk şifresiz", "High", "Disk şifrelemeyi aç.")
    if ayarlar["minimum_parola_uzunlugu"] < 12:
        ekle("Parola politikası zayıf", "Medium", "Minimum uzunluğu en az 12 yap.")
    if ayarlar["genis_yetki"]:
        ekle("Gereğinden geniş yetki", "High", "Yalnızca gerekli yetkileri ver.")
    if not ayarlar["log_aktif"]:
        ekle("Log kaydı kapalı", "Low", "Erişim kayıtlarını aç.")
    return bulgular


def main():
    # Sahte ayarları oku, kontrol et ve raporu kaydet.
    with (TEMEL / "ornek_ayarlar.json").open(encoding="utf-8") as dosya:
        ayarlar = json.load(dosya)
    bulgular = tara(ayarlar)
    cikti = TEMEL / "outputs"
    cikti.mkdir(exist_ok=True)
    with (cikti / "rapor.json").open("w", encoding="utf-8") as dosya:
        json.dump({"bulgu_sayisi": len(bulgular), "bulgular": bulgular},
                  dosya, ensure_ascii=False, indent=2)
    print("Bulgu sayısı:", len(bulgular))
    for bulgu in bulgular:
        print(bulgu["severity"], "-", bulgu["kural"])
    print("Rapor outputs/rapor.json dosyasına yazıldı.")


if __name__ == "__main__":
    main()
