# Bulut Yapılandırma Güvenlik Tarayıcısı

Bu proje tamamen sahte bir JSON dosyasındaki ayarları kontrol eder. Gerçek bulut hesabına bağlanmaz. Amaç, yanlış ayarları bulmak ve düzeltme önerisi vermektir.

## Dosyalar

- tarayici.py: Kontrol ve rapor oluşturma kodu
- test_tarayici.py: Üç otomatik güvenlik tarama testi
- ornek_ayarlar.json: Elle hazırlanmış sentetik veriler
- outputs/rapor.json: Kodun ürettiği bulgular
- docs/akis.svg: Akış şeması
- docs/Proje_Raporu.pdf: Kısa proje raporu
- NOTLAR.md: Denemeler ve sunum için açıklamalar

## Çalıştırma

Python 3 kurulu olmalıdır. Bu klasörde terminal açıp şu komutu çalıştırın.

```bash
python tarayici.py
```

Windows'ta gerekirse `py tarayici.py` kullanın. Ek paket gerekmez. Sonuç outputs/rapor.json dosyasına yazılır.

## Testleri çalıştırma

```bash
python test_tarayici.py
```

| Senaryo | Beklenen bulgu sayısı |
|---|---:|
| Tüm örnek güvenlik sorunları | 6 |
| MFA açıldığında | 5 |
| Tüm ayarlar düzeltildiğinde | 0 |

Testler örnek JSON dosyasını değiştirmez. Üç kontrol de başarılı olursa ekranda başarı mesajı görünür.

## Kurallar ve örnek sonuç

| Kontrol | Seviye | Öneri |
|---|---|---|
| Bucket herkese açık | Critical | Genel erişimi kapat |
| MFA kapalı | High | MFA aç |
| Disk şifresiz | High | Şifreleme aç |
| Minimum parola uzunluğu 12 altında | Medium | En az 12 yap |
| Geniş yetki | High | Yetkiyi sınırla |
| Log kapalı | Low | Log aç |

Örnek dosyada 6 bulgu vardır. Critical 1, High 3, Medium 1, Low 1.

## Veri kaynağı

Veriler bu proje için elle oluşturulmuştur. Gerçek kişi veya hesap bilgisi içermez. Python JSON açıklaması için https://docs.python.org/3/library/json.html adresine bakılabilir.

## Sınırlılıklar

1. Gerçek bulut servislerini ve API'leri kontrol etmez.
2. Yalnızca altı sabit kuralı kontrol eder.
3. Seviye değerleri eğitim amaçlıdır, gerçek risk ortamla değişebilir.
4. Eksik veya hatalı JSON alanlarında program hata verebilir.

## KVKK açısından değerlendirme

Herkese açık bucket kişisel veri içerirse yetkisiz erişime yol açabilir. Kapalı MFA, geniş yetki ve zayıf parola politikası hesap erişimi riskini artırabilir. Şifresiz disk verinin korunmasını zayıflatabilir. Logların kapalı olması erişimlerin incelenmesini zorlaştırabilir. Örnek veride kişisel veri yoktur. Gerçek ortamda veri türü ve erişim koşulları ayrıca değerlendirilmelidir.

## Sunum

Önce programı çalıştırıp raporu gösterin. Sonra akış şemasını açıklayın. Örneğin mfa_aktif değerini true yapıp tekrar çalıştırırsanız bulgu sayısı 5 olur.

## Teslim

GitHub deposuna dosyaları ekleyin. Ders yönergesindeki en az 5 gerçek commit ve en az 2 farklı gün koşulunu kendi çalışma sürecinizde tamamlayın. LMS'ye Python dosyasını, aynı çıktı dosyasını ve PDF raporunu yükleyin. Sunumdan önce çalışan ekranın görüntüsünü alın.


## Girdi alanları
`ornek_ayarlar.json` aşağıdaki alanları içerir. Mantıksal değerler JSON biçiminde `true` veya `false` olarak yazılır.

| Alan | Tür | Bulgu koşulu |
| --- | --- | --- |
| `bucket_herkese_acik` | boolean | `true` |
| `mfa_aktif` | boolean | `false` |
| `disk_sifreli` | boolean | `false` |
| `minimum_parola_uzunlugu` | sayı | 12'den küçük |
| `genis_yetki` | boolean | `true` |
| `log_aktif` | boolean | `false` |
