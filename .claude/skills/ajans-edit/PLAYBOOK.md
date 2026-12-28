# PLAYBOOK — Reels kalite standardı (Neon araştırması + eleştirisi, Aralık 2026)
Kaynak raporlar: /home/user/work/arastirma/{trend,kurgu,elestiri}.md
ÖNCELİK: Kullanıcının kuralları (SKILL.md, bellek) bu dosyadan üstündür. Kullanıcının kendi kurgusuna dokunma,
outro = son klibin devamı + blur + logo (değişmez), hızlandırma yok, denoise yok.

## ÖNCELİK SIRASI (kullanıcı, Aralık 2026)
1. Referans videoya uygunluk: kurgu ritmi, kesme yerleri, framing, ses kullanımı referansla aynı his. Neon'a önce referansı, sonra bizim kurguyu izlet → farkları listelet → düzelt → tekrar izlet. Revizesiz teslim hedef.
2. Güzel cut + uygun yerde punch-in/out + framing (kadraj: ürün/yüz merkezde, boş alan yok, dikey crop'ta konu kesilmez).
3. Müzik: Instagram'da viral sesler (bkz. MUSIC.md). Konuya uygun parça seçimini Neon'la yap.
4. Altyazı ve outro mevcut haliyle iyi — değiştirme.

## Hook (0–2 sn)
- Açılış = en güçlü an: cızırtı, kesim, peynir/sos, ilk lokma ya da en vurucu replik (cold-open). Tabela/dış cephe/boş yürüme ile AÇMA (mekan tanıtımında bile ilk 1 sn aksiyon, dış cephe sonra).
- Hook yazısı 4–7 kelime, 0.2 sn'de girer. Formüller: semt + iddia ("Pendik'te gerçek zırh kebabı arıyorsan dur"), zıtlık ("Çıtır kenar sevmiyorsan sakın…"), sayı + emek ("Sabah 06:00'da 40 kilo et…"), DM tetikleyici ("Bunu bitiririm diyen arkadaşını etiketle"), düello ("Adana mı Urfa mı? Kavga yorumda").
- Plan aşamasında: her içerikte ürünün FİNALİ (servis/ısırık) var mı kontrol et; yoksa kullanıcıya söyle.

## Ritim
- Ürün/süreç: klip 0.8–1.8 sn, hero shot 1.5–2.5 sn. 1.5 sn'den uzun donuk plan yok (qa.py yakalar).
- Skeçte replik arası ölü boşluk tıraşlanır (konuşma bitmeden asla kesilmez).
- Punch-in %103–110; beat'e kesmede aksiyonun zirvesi vuruşa ±1 kare.
- J-cut: sonraki klibin cızırtı/bıçak sesi 5–10 kare önce girsin.

## Ses
- Master -14 LUFS, true peak ≤ -1 dBTP, AAC 48k 192–256k.
- Konuşma altı müzik konuşmadan 12–18 dB aşağı (sidechain: threshold 0.04, ratio 4, attack 10, release 300).
- Ürün videosunda yemek sesi (cızırtı/çıtırtı/bıçak) müziğin altında kalmasın; gerekirse /home/user/work/sfx/sizzle_pisirme, bicak_kesme. Whoosh 15–25 sn'de en fazla 2–4.
- Ani müzik girişi/patlama yok; çizgi film SFX'i yok.

## Yazı / altyazı (1080x1920)
- Güvenli kutu: x 65–950, y 269–1248. Kapak/3:4 grid: y 240–1680.
- Altyazı: mevcut stilimiz (kullanıcı onaylı) aynen kalır; sadece güvenli kutu içinde olsun.
- Yazı şablonu / kart / grafik / sticker YOK. Ekranda sadece: altyazı, hook (uygun videoda), outro.

## Renk
- `scripts/grade.sh et|yesil|tatli|beyaz|kasap` → ffmpeg -vf. Önce tek karede dene. Kasap kırmızı vitrin ışığı için `kasap`. Global doygunluğu abartma.

## Kampanya/duyuru videoları
- Sipariş kanalı (telefon/WhatsApp), son tarih, semt eksikse kullanıcıya SOR (uydurma). Outro'ya küçük bilgi satırı eklenebilir — sadece kullanıcı onaylarsa.

## Teslim öncesi
- `python3 scripts/qa.py out.mp4 <outro_sn>` → LUFS/peak, ilk 3 sn hareket, donuk plan, sessiz boşluk + güvenli alan çizgili sheet. Sheet'e KENDİN bak.
- 3 soru: sessizken ilk 3 sn durduruyor mu? telefon hoparlöründe konuşma net mi? ne satıldığı 2 sn'de anlaşılıyor mu?

## Format fikirleri (plan yazarken)
ASMR hızlı kesim · mikrofonlu usta (cuma yoğunluğu) · sabah açılış/tencere turu (saat damgalı) · kötü yoruma mutfaktan cevap (gerçek yorum) · "bu tabak neden bu fiyat" maliyet dökümü · personel yemeği · POV · malzeme kökeni (Antep yağı → tabak) · ustanın imza hareketi serisi (aynı açı, loop) · düello · "X TL'ye masayı donattık" · cheese pull/ortadan kesim · açılıştan kapanışa 1 gün · ustanın 1 sırrı (kaydet CTA) · ilk ısırık tepkisi.
Algoritma: DM/paylaşım > kaydetme > beğeni; tamamlama %50+; açıklamada semt + ürün anahtar kelimesi, en çok 5 hashtag.

## Çekim ekibine iletilecek notlar
Lens sil · ışık yüze (pencere arkada olmasın) · kadrajda kablo/sinek öldürücü yok · kasapta streçsiz ürün + manuel WB · konuşmalı her çekimde yaka mikrofonu · her ürünün servis + ısırık planı · 60 fps (yavaşlatma için).
