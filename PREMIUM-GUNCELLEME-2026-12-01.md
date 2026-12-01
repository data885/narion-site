# NARION premium web güncellemesi — 1 Aralık 2026

Ana sayfa Smart HMD ve geleneksel nargile koleksiyonuna birlikte yer verir. Mobilde iki ürün görseli ilk ekranda gösterilir. Menü dört ana başlığa indirildi; parlama, kalabalık tanıtım alanları ve tekrar eden maliyet anlatımları sadeleştirildi.

Smart HMD henüz üretilmediği için geliştirme projesi olarak sunulur. Satış fiyatı, sipariş, teslim tarihi, doğrulanmış performans, mutlak güvenlik ve garantili tasarruf vaatleri kaldırıldı. Planlanan elektronik kit açıkça nihai olmayan bir liste olarak gösterilir.

Mevcut geleneksel takım fiyatları marka sahibinin teyidiyle korundu. Her fiyatın yanında Smart HMD, batarya ve şarj kitinin dahil olmadığı belirtilir. Modele özgü aksesuarlar ve teslimat ayrıntıları teklif sırasında netleşir.

Türkçe, İngilizce, Arapça ve Rusça ürün sayfaları, koleksiyon, paketler, bilgi formu ve ilgili tanıtım sayfaları aynı ürün durumu ve paket ayrımını kullanır. Eski kök URL'ler ilgili Türkçe sayfaya yönlenir. Uygulama ve 3B görüntüleyicinin işlevleri korunur; geliştirme/demonstrasyon açıklaması eklendi. Önceki PDF ve film dosyaları arşiv olarak korunur; yeni satış akışında kanıt veya güncel ürün taahhüdü olarak sunulmaz.

## Kaynak ve kontrol

- Güncel başlangıç sürümü: `2324c4f` (`data885/narion-site`, `main`).
- Sayfa üreticisi: `_arac/premium/build.py`.
- Tema ve etkileşim: `assets/premium.css`, `assets/premium.js`.
- Mevcut form gönderim servisi korunur. Yeni taleplerde paket bilgisi geleneksel takım veya Smart HMD geliştirme ilgisi olarak ayrılır.
- 146 yeni tema sayfasında yerel bağlantılar, görseller, tek ana başlık ve JSON-LD kontrol edildi.
- Tarayıcıda 320, 390, 768, 1024 ve 1440 piksel genişlikleri; mobil menü, koleksiyon filtreleri, modelden forma geçiş ve Smart HMD seçim özeti kontrol edildi.
- Formun gerçek sunucuya gönderimi denenmedi; sahte müşteri kaydı oluşturulmadı. Mevcut servis alanları ve istemci tarafı doğrulama korundu.
- Güncelleme öncesi yayın ZIP yedeği çalışma alanının `outputs` klasöründe tutuldu.

## Yeniden oluşturma

Depo kökünden `python3 _arac/premium/build.py` çalıştırılır. Sayfa metinleri üreticideki `COPY` sözlüğünde, model fiyatları `MODELS` listesinde tutulur. Bu üretici Smart HMD'yi yalnızca geliştirme projesi olarak sunar; ürün durumu değiştiğinde doğrulanmış bilgilerle güncellenmelidir.
