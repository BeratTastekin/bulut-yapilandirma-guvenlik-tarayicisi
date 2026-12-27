# Çalışma notları

1. İlk olarak sahte ayarları JSON dosyasına yazdım.
2. Her ayar için bir if kontrolü oluşturdum.
3. Bulguları bir listeye ekleyen küçük bir fonksiyon kullandım.
4. Programı çalıştırınca altı bulgu gördüm.
5. Sonuçları JSON dosyasına yazarak tekrar incelemeyi kolaylaştırdım.

Bu notları kendi denemelerinize göre güncelleyin.

## Kısa soru ve cevaplar

- JSON nedir? Anahtar ve değerleri saklayan bir veri biçimidir.
- MFA nedir? Girişte birden fazla doğrulama yöntemi kullanmaktır.
- if ne yapar? Koşul doğruysa altındaki kodu çalıştırır.
- not ne yapar? Doğruyu yanlış, yanlışı doğru yapar.
- append ne yapar? Listeye yeni bir eleman ekler.
- severity nedir? Bulgunun önem seviyesidir.
- with open ne yapar? Dosyayı açar ve işlem bitince kapatır.
- json.dump ne yapar? Veriyi JSON biçiminde dosyaya yazar.
- len ne yapar? Listedeki eleman sayısını verir.

## Canlı değişiklik

ornek_ayarlar.json içinde mfa_aktif değerini false yerine true yapın. Tekrar çalıştırınca MFA bulgusu kaybolur ve sayı 5 olur. Sonra eski değeri geri yükleyip programı tekrar çalıştırın.

## Kodun açıklaması

- import json, JSON okuma ve yazma aracını getirir.
- pathlib içinden Path, dosya yollarını oluşturmayı sağlar.
- TEMEL, Python dosyasının bulunduğu klasördür.
- tara fonksiyonu ayarları alır ve bulguları döndürür.
- bulgular boş bir listedir.
- ekle fonksiyonu kural, seviye ve öneriyi sözlük olarak listeye ekler.
- Her if satırı bir güvenlik ayarını kontrol eder.
- Köşeli parantez içindeki isim JSON alanını seçer.
- < 12, parola uzunluğunun 12'den küçük olup olmadığını kontrol eder.
- return bulgular listeyi tara fonksiyonundan geri verir.
- main dosyayı açar ve json.load ile okur.
- mkdir klasörü oluşturur. exist_ok klasör varsa hata verilmesini önler.
- json.dump raporu yazar. indent girintiyi ayarlar.
- ensure_ascii=False Türkçe harflerin okunmasını sağlar.
- print ekrana yazar. for her bulguyu sırayla gösterir.
- __name__ kontrolü dosya doğrudan çalıştırıldığında main fonksiyonunu çağırır.
