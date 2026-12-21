# MÜZİK — viral şarkı kütüphanesi ve seçim akışı
Kütüphane: /home/user/work/lib/viral/ · katalog: katalog.json (her parça: q, file, src, dur, neon{dogru,bpm,mood,en_iyi,drop,tip,mekan,uyari})
Araç: scripts/muzik.py (charts | get "Sanatçı - Şarkı" | ig <reel_url> [isim] | list)

## Öncelik
1. Referans videoda viral ses varsa → `muzik.py ig <referans_reel_url>` ile O SES (birebir, senkronlu).
2. Yoksa kütüphaneden Neon seçer (aşağıdaki akış). Mixkit/telifsiz SADECE kütüphanede uyan yoksa.
3. Yöresel kebapçı havası gereken yerde yoresel tipi.

## Seçim akışı (her video)
1. Kurguyu müziksiz render et (düşük kalite kopya yeter).
2. Neon'a: videoyu + katalog.json'daki uygun tip/mekan adaylarını (5-8 tane) ver → "izle, dinle, en uygun parçayı ve hangi saniyeden başlatılacağını (drop'u hangi kesmeye denk gelsin) seç, gerekçesiyle" de.
3. Seçilen bölümü `en_iyi` aralığından kes, drop'u Neon'un dediği kesmeye hizala; kesmeleri beat'e oturt (librosa).
4. Konuşmalı videoda vokalli şarkı → sidechain ducking, konuşmadan 12-18 dB aşağı; vokal çakışıyorsa slowed/enstrümantal tercih.
5. Final render'ı Neon'a tekrar dinlet ("müzik seviyesi, uyum, giriş-çıkış doğal mı?").
6. Kullandığın parçayı /home/user/work/music_used.txt'ye yaz; aynı mekanda üst üste aynı parçayı kullanma.

## Yöresel
- Kebapçı/pideci/kasapta yöresel parçalar: katalogda neon.sozsuz = vokalsiz bölümler [[baş,bit]]. Konuşmalı videoda ve ürün montajında SÖZSÜZ bölümü kullan; drop'u ana kesmeye oturt.
- Bölge eşleşmesi: Urfa/Antep/Adana → kebapçı; Karadeniz horon/kemençe → pideci; Ankara/halay → lokanta/kasap; ağır bağlama → usta/esnaf hikâyesi.
- Kısıt: SoundCloud'daki resmi kayıtlar DRM'li, YouTube bot doğrulaması istiyor → çoğu yöresel parça 30 sn önizleme. Tam sürüm gerekirse kullanıcıdan dosya iste veya parçayı kullanan bir reel'den `muzik.py ig` ile çek.

## Haftalık güncelleme
- `muzik.py charts` (Spotify TR günlük, yükselenler önce) + Neon'a web'den "bu hafta Instagram Reels Türkiye trend sesler / yemek hesaplarında kullanılan sesler" araştırması → yeni parçaları `get` ile indir → Neon dinleme/etiketleme (dogru=false olanları sil).
- Deezer/iTunes 30 sn önizleme sadece SoundCloud'da tam sürüm yoksa (30 sn çoğu Reels'a yeter ama en_iyi aralığı o 30 sn'dir).

## Paylaşım notu (kullanıcıya iletilebilir)
Instagram'a yüklerken aynı şarkıyı IG müzik kütüphanesinden de seçmek reel'i trend sese bağlar. İşletme hesaplarında bazı popüler şarkılar kısıtlı olabilir.
