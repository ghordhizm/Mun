# Kütüphane (font + müzik)
## Fontlar
- fonts/ (eski set) + fonts/lib/ : 61 TTF, hepsi Türkçe karakterli (ğ ş ı İ ç ö ü). Katalog görseli: /home/user/work/lib/Font_Katalog.png
- Kebapçı Kemal altın çekilişi: hook'ta SADECE altyazı; hook bitince sarı BÜYÜK HARF 2 satır "ALTIN ÇEKİLİŞİNDE / N. CUMA!" + altında kırmızı kutu "BU HAFTA KİM KAZANDI?" (`title_style:"sari"`, `title_box`, `title_size:124`, `title_top:98`, `title_start`). Outroda müzik yok, klip geri sarılmaz.
- ALTYAZI SENKRONU: whisper zamanlarına güvenme (0.1–0.7 sn şaşıyor). Bitmiş konuşma sesini `scripts/altyazi_hizala.py` ile hizala (örnek betik: girdi yolları r11/, kon16.wav; Türkçe wav2vec2). Yazı klip bitene kadar dursun, küçük boşluklarda yanıp sönmesin. Yumuşak sahne geçişi: segmentte `xin`, ses için `fin`/`fout`.
- SES KURMA: `_seg` seslerini uç uca ekleme (kesimlerde ve outro başında boşluk/tık yapıyor). `scripts/ses_kur.py` gibi ham kayıttan çapraz geçişle tek parça kur (örnek betik; yollar ve foto parçaları projeye göre değişir). Outro sesi son klibin kesintisiz devamı + ~1 sn yumuşak sönme. Teslimden önce 10 ms'lik boşluk taraması yap.
- Klip, konuşan kişinin ağzı yeni cümleye açılmadan bitmeli; geçişte `xhold:true` son kareyi dondurur.
- Kebapçı (Eski Kebap) başlık: Anton (beyaz, 4px siyah kenar, arka plansız) — ürün/tanıtım videoları. Kırmızı kutulu başlık SADECE akım videolarında.
## Müzik
- Mixkit katalog: mixkit_katalog.tsv (tür, id, isim, url). Türk/yöresel yok; en yakın: arabic (Lazy Camel 1104, Feast From The East 829).
- Kebapçılarda arka plan YÖRESEL olmalı (bağlama, zurna-davul, darbuka, halay). Kaynak: YouTube "telifsiz" kanalları. Bu sunucudan YouTube "bot değilim" doğrulaması istiyor → cookies.txt gerekiyor ya da kullanıcı parçaları gönderir.
- Aday telifsiz yöresel parçalar (YouTube id): HVmQuZhRwRs Coşku halay davul-zurna · P6CDGtdaz7s Halay (Mehmet Faal) · 6qpqbMErpww Telifsiz halay fon · 2xeru1TahgI Bozlak bağlama · 5l60RyldSL0 Cumbullu bağlama · 7ErkDULZ8h8 Bir Mumdur bağlama · SBate7dARzc Sokağın Sesini Dinle · tgvHcEYxMNc Hicaz kafe enstrümantal
- İndirilen yöresel parçalar: /home/user/work/lib/music/yoresel/ (her videoda farklı parça; music_used.txt'ye yaz)
