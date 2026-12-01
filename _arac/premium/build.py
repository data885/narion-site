from pathlib import Path
import html, json, re, shutil
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
H = html.escape
VERSION = '20261201'
MODELS = [
 ('koza','KOZA','modern',23900,'Ceviz dokusu, panoramik pencere ve kapsül form.','Walnut texture, a panoramic window and a capsule silhouette.'),
 ('ladin','LADİN','modern',22900,'Balıksırtı ahşap detaylar ve dengeli metal çizgiler.','Chevron wood details and balanced metal lines.'),
 ('manolya','MANOLYA','classic',17900,'Ahşap ve metalin buluştuğu zamansız bir siluet.','A timeless silhouette combining wood and metal.'),
 ('zeytin','ZEYTİN','modern',20900,'Küresel hazneyi çevreleyen akıcı ahşap kanatlar.','Flowing wooden wings surrounding a spherical reservoir.'),
 ('ardic','ARDIÇ','modern',20900,'Kompakt gövde ve sıcak ahşap vurgular.','A compact body with warm wooden accents.'),
 ('kemer','KEMER','modern',17900,'Mimari bir çerçeve, belirgin ve dengeli bir duruş.','An architectural frame with a distinctive, balanced stance.'),
 ('yorunge','YÖRÜNGE','modern',15900,'Dairesel çizgilerle şekillenen heykelsi bir tasarım.','A sculptural design shaped by circular lines.'),
 ('cakil','ÇAKIL','modern',14900,'Yumuşak kavisler ve sade bir yüzey karakteri.','Soft curves and a restrained surface character.'),
 ('servi','SERVİ','classic',20900,'Uzun ahşap kolonuyla klasik ritüele zarif bir yorum.','An elegant take on the classic ritual with a tall wooden column.'),
 ('yalin','YALIN','classic',14900,'Sade çizgiler, doğal dokular ve açık bir siluet.','Clean lines, natural textures and an open silhouette.'),
 ('aura','AURA','prestige',20900,'Ahşap ve metal çerçeve içinde damla formlu hazne.','A teardrop reservoir framed by wood and metal.'),
 ('monolit','MONOLİT','prestige',24900,'Dikey kolon ve geometrik hazneyle mimari bir karakter.','An architectural character with a vertical column and geometric reservoir.'),
 ('inci','İNCİ','prestige',17900,'Açık tonlar ve oval çerçeveyle sakin bir zarafet.','Quiet elegance in light tones and an oval frame.'),
 ('prizma','PRİZMA','technology',17900,'Geometrik çizgiler ve koyu yüzeylerle modern bir duruş.','A modern stance with geometric lines and dark surfaces.'),
 ('ocak','OCAK','technology',17900,'Masaüstü formunu yeniden yorumlayan modüler tasarım.','A modular design reinterpreting the tabletop form.'),
 ('fener','FENER','technology',17900,'Kule silueti ve sade koyu yüzeyler.','A tower silhouette with clean dark surfaces.'),
 ('nomad','NOMAD','technology',14900,'Taşımayı düşünenler için kompakt bir tasarım yaklaşımı.','A compact design approach with portability in mind.'),
]

COPY = {
'tr': {
 'nav':['Smart HMD','Nargile takımları','Paketler','Hakkımızda'], 'contact':'Bilgi alın', 'menu':'Menü', 'skip':'İçeriğe geç',
 'dev':'Geliştirme aşamasında', 'collection':'Nargile koleksiyonu', 'concept':'Tasarım görselleştirmesi',
 'hero_k':'NARION · TASARIM & RİTÜEL', 'hero':'Ritüelin<br><em>yeni yorumu.</em>',
 'hero_p':'Karakter sahibi nargile takımları. Kömürsüz ısıtma için geliştirdiğimiz Smart HMD. Aynı tasarım anlayışının iki ayrı ifadesi.',
 'hmd_cta':'Smart HMD’yi keşfet', 'models_cta':'Nargile takımlarını incele',
 'hero_note':'Smart HMD henüz üretilmedi. Mühendislik ve prototip geliştirme çalışmaları sürüyor.',
 'featured_k':'NARGİLE TAKIMLARI', 'featured_h':'Mekânınıza eşlik eden <em>karakterler.</em>',
 'featured_p':'Ahşabın sıcaklığından metalin yalın çizgilerine. Size yakın gelen silueti bulun.',
 'allmodels':'17 modeli keşfet', 'detail':'Modeli incele', 'from':'Geleneksel takım', 'vat':'KDV dahil',
 'price_note':'Geleneksel takım fiyatı. Smart HMD dahil değildir.', 'launch':'Lansman fiyatı',
 'hmd_k':'NARION SMART HMD', 'hmd_h':'Kömürsüz ısıtma.<br><em>Üzerinde çalışıyoruz.</em>',
 'hmd_p':'Smart HMD ile geleneksel nargile ritüeline kontrollü elektrikli ısıtma eklemeyi hedefliyoruz. Tasarım ve mühendislik çalışmaları sürüyor; henüz satışa hazır bir ürünümüz yok.',
 'hmd_features':['Elektrikli ısıtma','Değiştirilebilir güç kartuşu','Cihaz üzerinden kontrol'],
 'hmd_feature_notes':['Kömür yerine seramik ısıtıcı kullanmayı hedefliyoruz.','Seans sırasında güç modülünü yenilemek için geliştiriliyor.','Sıcaklık ayarını basit bir arayüzle yönetmeyi planlıyoruz.'],
 'planned':'Hedeflenen özellikler', 'notify':'Gelişmelerden haberdar ol', 'hmd_status':'Üretim ve test süreci tamamlanmadı. Performans, uyumluluk, paket içeriği, fiyat ve çıkış tarihi kesinleşmedi.',
 'packages_k':'PAKETLER AÇIK VE NET', 'packages_h':'Takım ayrı.<br><em>Smart HMD ayrı.</em>',
 'packages_p':'Geleneksel takım fiyatları yalnızca nargile takımına aittir. Elektronik lüle ve batarya seti bu fiyatlara dahil değildir.',
 'classic':'Geleneksel nargile takımı', 'classic_items':['Seçilen modelin gövdesi ve su haznesi','Marpuç ve ağızlık','Geleneksel lüle ve uygun bağlantı parçaları','Modele uygun koruyucu kutu'],
 'classic_note':'Modele özgü aksesuarlar, lüle tipi ve kesin kutu içeriği teklifinizde tek tek belirtilir. Mevcut model için üretim ve teslimat bilgisini bizimle netleştirin.',
 'hmdkit':'Smart HMD · Planlanan kit', 'kit_items':['Elektronik lüle / ısıtma ünitesi','İki değiştirilebilir batarya kartuşu','Şarj istasyonu','Şarj kablosu ve güç adaptörü'],
 'kit_note':'Bu liste hedeflenen paket tasarımıdır. Nihai donanım ve adetler testlerden sonra netleşecek. Şu anda satış, ödeme veya teslimat taahhüdü yoktur.',
 'package_cta':'Takım paketini öğren', 'trade_k':'KAFE, LOUNGE & OTELLER', 'trade_h':'Mekânınıza uygun<br><em>bir koleksiyon.</em>',
 'trade_p':'Model, adet ve tasarım tercihinizi birlikte değerlendirelim. Geleneksel takım teklifini Smart HMD geliştirme programından ayrı hazırlayalım.', 'trade_cta':'Kurumsal görüşme iste',
 'faq':'Merak edilenler', 'faqs':[
 ['Smart HMD şu anda satılıyor mu?','Hayır. Smart HMD henüz üretilemedi; geliştirme çalışmaları devam ediyor. Bu aşamada fiyat, teslimat tarihi veya doğrulanmış performans sözü vermiyoruz.'],
 ['Takım fiyatına elektronik lüle dahil mi?','Hayır. Sitedeki fiyatlar geleneksel nargile takımı içindir. Smart HMD ve batarya/şarj kiti ayrı bir geliştirme projesidir.'],
 ['Görseller nihai ürünü mü gösteriyor?','Görseller tasarım görselleştirmeleridir. Özellikle Smart HMD’nin nihai ölçüleri, malzemeleri ve parçaları geliştirme sürecinde değişebilir.'],
 ['Bilgi talebi ödeme gerektiriyor mu?','Hayır. Bilgi talebi ve Smart HMD gelişme bildirimi için ödeme alınmaz; bunlar sipariş veya teslimat garantisi oluşturmaz.']],
 'form_h':'Size nasıl yardımcı olabiliriz?', 'form_p':'Bir takım için paket ve teslimat bilgisi isteyin veya Smart HMD geliştirme haberlerine ilginizi bildirin. Bu form sipariş oluşturmaz ve ödeme almaz.',
 'name':'Adınız soyadınız', 'email':'E-posta', 'phone':'Telefon / WhatsApp', 'city':'Şehir / ülke', 'interest':'İlgi alanınız', 'note':'Mesajınız', 'optional':'İsteğe bağlı', 'send':'Bilgi talebi gönder', 'success':'Talebiniz alındı.',
 'summary':'Talebinizin özeti', 'classic_request':'Geleneksel takım · paket ve teslimat bilgisi', 'hmd_request':'Smart HMD · yalnızca geliştirme haberleri', 'no_payment':'Ödeme alınmaz. Sipariş veya teslimat taahhüdü değildir.',
 'about_h':'Tasarımın etrafında<br><em>buluşuyoruz.</em>', 'about_p':'NARION, İstanbul’dan yola çıkan bir nargile tasarım markası. Ahşap, metal ve hazne formunu yaşam alanıyla birlikte düşünüyoruz. Koleksiyonumuzun yanında, kömürsüz elektrikli ısıtma için Smart HMD üzerinde çalışıyoruz.',
 'footer':'Karakter sahibi nargile takımları ve geliştirme aşamasındaki Smart HMD.', 'rights':'Tüm hakları saklıdır.', 'visual_note':'Koleksiyon görselleri tasarım sunumudur. Kesin malzeme, ölçü ve teslimat detayları teklif sırasında teyit edilir.',
 'catalog_h':'On yedi siluet.<br><em>Size yakın olanı bulun.</em>', 'filters':['Tüm modeller','Modern','Klasik','Prestij','Teknoloji'],
 'model_heading':'Tasarım karakteri', 'quote':'Paket ve teslimat bilgisi alın', 'model_note':'Bu fiyat geleneksel nargile takımına aittir. Smart HMD, batarya kartuşları ve elektronik şarj istasyonu dahil değildir.',
 'back':'Koleksiyona dön', 'tech_h':'Tasarımın ardındaki<br><em>geliştirme süreci.</em>',
 'tech_p':'Smart HMD için ısı yönetimi, güç yerleşimi ve mekanik uyum üzerinde çalışıyoruz. Tasarım görselleri üretim doğrulaması yerine geçmez. Çalışma süresi, dış yüzey sıcaklığı, uyumluluk ve diğer teknik değerler testlerle netleştiğinde paylaşılacak.',
 'parts_h':'Takımınıza uygun<br><em>parçayı birlikte bulalım.</em>', 'parts_p':'Modelinizi ve ihtiyaç duyduğunuz parçayı bize iletin. Hazne, marpuç, ağızlık ve bağlantı parçaları için uyumluluk, bulunabilirlik ve fiyat bilgisini kontrol edelim.',
 'future_h':'Yeni malzemeler.<br><em>Yeni ihtimaller.</em>', 'future_p':'Polimer hazne ve yeni malzeme seçenekleri geleceğe dönük tasarım araştırmalarıdır. Bugünkü geleneksel takım paketine dahil bir özellik veya kesinleşmiş üretim sözü değildir.',
 'compare_h':'Karakterleri<br><em>yan yana keşfedin.</em>', 'guide_h':'NARION’u<br><em>yakından tanıyın.</em>',
 'demo':'Arayüz demosu · Smart HMD henüz üretilmedi. Ekrandaki değerler ürün performansı kanıtı değildir.',
},
'en': {
 'nav':['Smart HMD','Hookah collection','Packages','About'], 'contact':'Get in touch', 'menu':'Menu', 'skip':'Skip to content',
 'dev':'In development', 'collection':'Hookah collection', 'concept':'Design visualization',
 'hero_k':'NARION · DESIGN & RITUAL', 'hero':'A new expression<br><em>of the ritual.</em>',
 'hero_p':'Hookahs with character. Smart HMD, our electric heating project. Two expressions of the same approach to design.',
 'hmd_cta':'Discover Smart HMD', 'models_cta':'Explore the hookahs', 'hero_note':'Smart HMD has not yet been manufactured. Engineering and prototype development are ongoing.',
 'featured_k':'THE HOOKAH COLLECTION', 'featured_h':'Character for<br><em>your space.</em>', 'featured_p':'From warm wood to clean metal lines. Find a silhouette that feels like yours.',
 'allmodels':'Explore all 17 designs', 'detail':'Explore model', 'from':'Traditional hookah set', 'vat':'VAT included', 'price_note':'Traditional set price. Smart HMD is not included.', 'launch':'Launch price',
 'hmd_k':'NARION SMART HMD', 'hmd_h':'Electric heating.<br><em>A work in progress.</em>', 'hmd_p':'We are developing Smart HMD to bring controlled electric heating to the traditional hookah ritual. Design and engineering work continue; it is not ready for sale.',
 'hmd_features':['Electric heating','Replaceable power cartridge','On-device control'], 'hmd_feature_notes':['We aim to use a ceramic heater instead of charcoal.','Being developed for replacing the power module during a session.','A simple interface for managing temperature is planned.'],
 'planned':'Planned features', 'notify':'Follow development', 'hmd_status':'Manufacturing and testing are incomplete. Performance, compatibility, final package, price and launch date are not confirmed.',
 'packages_k':'CLEAR PACKAGE CONTENTS', 'packages_h':'The hookah set.<br><em>The separate HMD project.</em>', 'packages_p':'Collection prices are for traditional hookah sets only. The electronic head, batteries and charger are not included.',
 'classic':'Traditional hookah set', 'classic_items':['Selected model body and water reservoir','Hose and mouthpiece','Traditional bowl and suitable connectors','Protective case for the selected model'],
 'classic_note':'Model-specific accessories, bowl type and exact contents are itemized in your quotation. Ask us to confirm production and delivery details.',
 'hmdkit':'Smart HMD · Planned kit', 'kit_items':['Electronic bowl / heating unit','Two replaceable battery cartridges','Charging station','Charging cable and power adapter'],
 'kit_note':'This is a planned package. Final hardware and quantities depend on testing. No current sale, payment or delivery commitment is offered.',
 'package_cta':'Ask about the set', 'trade_k':'CAFÉS, LOUNGES & HOTELS', 'trade_h':'A collection<br><em>for your venue.</em>', 'trade_p':'Let us discuss models, quantities and design preferences. Traditional set quotations are separate from the Smart HMD development project.', 'trade_cta':'Discuss your venue',
 'faq':'Questions, answered', 'faqs':[['Is Smart HMD available now?','No. It has not yet been manufactured and development is ongoing. Price, delivery date and verified performance are not confirmed.'],['Is the electronic head included in set prices?','No. Prices cover traditional hookah sets. Smart HMD and its battery/charging kit are a separate development project.'],['Do the images show final products?','They are design visualizations. Smart HMD dimensions, materials and components may change during development.'],['Does an enquiry require payment?','No. Enquiries and development updates require no payment and do not constitute an order or delivery guarantee.']],
 'form_h':'How can we help?', 'form_p':'Ask about a traditional set or express interest in Smart HMD development updates. This form does not place an order or collect payment.', 'name':'Full name', 'email':'Email', 'phone':'Phone / WhatsApp', 'city':'City / country', 'interest':'Your interest', 'note':'Your message', 'optional':'Optional', 'send':'Send enquiry', 'success':'Your enquiry has been received.',
 'summary':'Your enquiry', 'classic_request':'Traditional set · package and delivery information', 'hmd_request':'Smart HMD · development updates only', 'no_payment':'No payment. This is not an order or delivery commitment.',
 'about_h':'Gathered around<br><em>design.</em>', 'about_p':'NARION is a hookah design brand from Istanbul. We consider wood, metal and reservoir forms as part of a living space. Alongside the collection, we are developing Smart HMD for electric heating.',
 'footer':'Hookahs with character and Smart HMD, currently in development.', 'rights':'All rights reserved.', 'visual_note':'Collection images are design presentations. Final materials, dimensions and delivery details are confirmed with your quotation.',
 'catalog_h':'Seventeen silhouettes.<br><em>Find your character.</em>', 'filters':['All models','Modern','Classic','Prestige','Technology'], 'model_heading':'Design character', 'quote':'Ask about package and delivery', 'model_note':'This is the traditional hookah set price. Smart HMD, battery cartridges and the electronic charging station are not included.', 'back':'Back to collection',
 'tech_h':'Behind the design.<br><em>Development in progress.</em>', 'tech_p':'We are working on thermal management, power-module placement and mechanical fit. Design images do not verify manufacturing feasibility. Runtime, surface temperature, compatibility and other specifications will be shared once established through testing.',
 'parts_h':'Let us find<br><em>the right part.</em>', 'parts_p':'Tell us your model and the part you need. We will check compatibility, availability and pricing for reservoirs, hoses, mouthpieces and connectors.',
 'future_h':'New materials.<br><em>New possibilities.</em>', 'future_p':'Polymer reservoirs and new material options are future design research, not an included feature of today’s traditional sets or a confirmed production commitment.', 'compare_h':'Explore the designs<br><em>side by side.</em>', 'guide_h':'Get to know<br><em>NARION.</em>', 'demo':'Interface demo · Smart HMD has not yet been manufactured. Displayed values are not evidence of product performance.',
},
'ar': {
 'nav':['Smart HMD','مجموعة النرجيلة','محتويات العبوات','من نحن'], 'contact':'تواصل معنا', 'menu':'القائمة', 'skip':'انتقل إلى المحتوى', 'dev':'قيد التطوير', 'collection':'مجموعة النرجيلة', 'concept':'تصوّر تصميمي',
 'hero_k':'NARION · التصميم والطقوس', 'hero':'تعبير جديد<br><em>عن الطقوس.</em>', 'hero_p':'نراجيل ذات طابع مميز. وSmart HMD، مشروعنا للتسخين الكهربائي. تعبيران عن رؤية واحدة للتصميم.', 'hmd_cta':'اكتشف Smart HMD', 'models_cta':'استكشف النراجيل', 'hero_note':'لم يُصنّع Smart HMD بعد. تتواصل أعمال الهندسة وتطوير النموذج الأولي.',
 'featured_k':'مجموعة النرجيلة', 'featured_h':'طابع يرافق<br><em>مساحتك.</em>', 'featured_p':'من دفء الخشب إلى خطوط المعدن. اختر الشكل الأقرب إلى ذوقك.', 'allmodels':'استكشف التصاميم الـ17', 'detail':'استكشف الموديل', 'from':'طقم نرجيلة تقليدي', 'vat':'شامل الضريبة', 'price_note':'سعر الطقم التقليدي. لا يشمل Smart HMD.', 'launch':'سعر الإطلاق',
 'hmd_k':'NARION SMART HMD', 'hmd_h':'تسخين كهربائي.<br><em>نعمل على تطويره.</em>', 'hmd_p':'نطوّر Smart HMD لإضافة تسخين كهربائي قابل للتحكم إلى طقوس النرجيلة التقليدية. يتواصل التصميم والعمل الهندسي؛ المنتج غير جاهز للبيع.', 'hmd_features':['تسخين كهربائي','خرطوشة طاقة قابلة للاستبدال','تحكم على الجهاز'], 'hmd_feature_notes':['نستهدف استخدام سخان سيراميكي بدلاً من الفحم.','نعمل على إتاحة تبديل وحدة الطاقة أثناء الجلسة.','نخطط لواجهة بسيطة للتحكم بالحرارة.'], 'planned':'الخصائص المستهدفة', 'notify':'تابع أخبار التطوير', 'hmd_status':'التصنيع والاختبارات غير مكتملين. لم تتأكد مواصفات الأداء والتوافق ومحتويات العبوة والسعر وموعد الإطلاق.',
 'packages_k':'محتويات واضحة', 'packages_h':'الطقم التقليدي.<br><em>ومشروع HMD منفصل.</em>', 'packages_p':'الأسعار تخص أطقم النرجيلة التقليدية فقط، ولا تشمل الرأس الإلكتروني أو البطاريات أو الشاحن.', 'classic':'طقم نرجيلة تقليدي', 'classic_items':['جسم الموديل المختار وخزان الماء','خرطوم وقطعة فم','رأس تقليدي ووصلات مناسبة','علبة حماية للموديل المختار'], 'classic_note':'تُذكر الملحقات ونوع الرأس والمحتويات النهائية في عرض السعر. تواصل معنا لتأكيد الإنتاج والتسليم.', 'hmdkit':'Smart HMD · العبوة المخططة', 'kit_items':['وحدة الرأس والتسخين الإلكتروني','خرطوشتا بطارية قابلتان للاستبدال','محطة شحن','كابل شحن ومحول طاقة'], 'kit_note':'هذه عبوة مخططة، وتُحدد المكونات والأعداد النهائية بعد الاختبارات. لا يوجد حالياً بيع أو دفع أو التزام بالتسليم.', 'package_cta':'استفسر عن الطقم',
 'trade_k':'المقاهي واللاونج والفنادق', 'trade_h':'مجموعة تناسب<br><em>مكانك.</em>', 'trade_p':'لنتحدث عن الموديلات والكميات وتفضيلات التصميم. عروض الأطقم التقليدية منفصلة عن مشروع تطوير Smart HMD.', 'trade_cta':'استفسار للأعمال',
 'faq':'أسئلة شائعة', 'faqs':[['هل Smart HMD متاح الآن؟','لا. لم يُصنّع بعد، والتطوير مستمر. السعر والتسليم والأداء المؤكد غير محددة.'],['هل الرأس الإلكتروني مشمول في السعر؟','لا. الأسعار للأطقم التقليدية. Smart HMD وملحقات طاقته مشروع تطوير منفصل.'],['هل الصور للمنتج النهائي؟','إنها تصورات تصميمية. قد تتغير الأبعاد والمواد والمكونات أثناء التطوير.'],['هل يتطلب الاستفسار دفعاً؟','لا. لا يتطلب الاستفسار أو متابعة التطوير أي دفع، ولا يشكل طلب شراء أو ضمان تسليم.']],
 'form_h':'كيف نساعدك؟', 'form_p':'استفسر عن طقم تقليدي أو عبّر عن اهتمامك بأخبار تطوير Smart HMD. هذا النموذج لا ينشئ طلب شراء ولا يتطلب دفعاً.', 'name':'الاسم الكامل', 'email':'البريد الإلكتروني', 'phone':'الهاتف / واتساب', 'city':'المدينة / البلد', 'interest':'اهتمامك', 'note':'رسالتك', 'optional':'اختياري', 'send':'أرسل الاستفسار', 'success':'تم استلام استفسارك.', 'summary':'ملخص الاستفسار', 'classic_request':'طقم تقليدي · معلومات العبوة والتسليم', 'hmd_request':'Smart HMD · أخبار التطوير فقط', 'no_payment':'دون دفع. ليس طلب شراء أو التزام تسليم.',
 'about_h':'نجتمع حول<br><em>التصميم.</em>', 'about_p':'NARION علامة لتصميم النرجيلة من إسطنبول. نفكر في الخشب والمعدن والخزان كجزء من المساحة. وإلى جانب المجموعة، نعمل على تطوير Smart HMD للتسخين الكهربائي.', 'footer':'نراجيل ذات طابع مميز وSmart HMD قيد التطوير.', 'rights':'جميع الحقوق محفوظة.', 'visual_note':'الصور عروض تصميمية. تُؤكد المواد والأبعاد والتسليم في عرض السعر.',
 'catalog_h':'سبعة عشر شكلاً.<br><em>اختر طابعك.</em>', 'filters':['كل الموديلات','حديث','كلاسيكي','فاخر','تقني'], 'model_heading':'طابع التصميم', 'quote':'استفسر عن العبوة والتسليم', 'model_note':'السعر للطقم التقليدي. لا يشمل Smart HMD أو البطاريات أو محطة الشحن.', 'back':'العودة إلى المجموعة',
 'tech_h':'خلف التصميم.<br><em>تطوير متواصل.</em>', 'tech_p':'نعمل على إدارة الحرارة وموضع الطاقة والتوافق الميكانيكي. التصورات لا تثبت قابلية التصنيع. سنشارك زمن التشغيل وحرارة السطح والتوافق عند تأكيدها بالاختبارات.', 'parts_h':'لنجد القطعة<br><em>المناسبة لك.</em>', 'parts_p':'أخبرنا بالموديل والقطعة المطلوبة للتحقق من التوافق والتوافر والسعر.', 'future_h':'مواد جديدة.<br><em>احتمالات جديدة.</em>', 'future_p':'الخزانات البوليمرية والمواد الجديدة أبحاث مستقبلية، وليست ضمن عبوة الطقم التقليدي الحالية أو التزام إنتاج مؤكد.', 'compare_h':'استكشف التصاميم<br><em>جنباً إلى جنب.</em>', 'guide_h':'تعرّف إلى<br><em>NARION.</em>', 'demo':'عرض واجهة · لم يُصنّع Smart HMD بعد. القيم المعروضة ليست دليلاً على الأداء.',
},
'ru': {
 'nav':['Smart HMD','Коллекция кальянов','Комплектация','О нас'], 'contact':'Связаться', 'menu':'Меню', 'skip':'К содержимому', 'dev':'В разработке', 'collection':'Коллекция кальянов', 'concept':'Визуализация дизайна',
 'hero_k':'NARION · ДИЗАЙН И РИТУАЛ', 'hero':'Новое выражение<br><em>ритуала.</em>', 'hero_p':'Кальяны с характером. Smart HMD — наш проект электрического нагрева. Два выражения единого подхода к дизайну.', 'hmd_cta':'Открыть Smart HMD', 'models_cta':'Смотреть кальяны', 'hero_note':'Smart HMD ещё не изготовлен. Инженерная работа и разработка прототипа продолжаются.',
 'featured_k':'КОЛЛЕКЦИЯ КАЛЬЯНОВ', 'featured_h':'Характер<br><em>вашего пространства.</em>', 'featured_p':'От тёплого дерева до чистых линий металла. Найдите свой силуэт.', 'allmodels':'Все 17 моделей', 'detail':'Смотреть модель', 'from':'Традиционный комплект', 'vat':'НДС включён', 'price_note':'Цена традиционного комплекта. Smart HMD не включён.', 'launch':'Стартовая цена',
 'hmd_k':'NARION SMART HMD', 'hmd_h':'Электрический нагрев.<br><em>Работа продолжается.</em>', 'hmd_p':'Мы разрабатываем Smart HMD, чтобы добавить управляемый электрический нагрев к традиционному ритуалу. Дизайн и инженерные работы продолжаются; устройство не готово к продаже.', 'hmd_features':['Электрический нагрев','Сменный картридж питания','Управление на устройстве'], 'hmd_feature_notes':['Планируем использовать керамический нагреватель вместо угля.','Разрабатываем замену модуля питания во время сеанса.','Планируем простой интерфейс настройки температуры.'], 'planned':'Планируемые функции', 'notify':'Следить за разработкой', 'hmd_status':'Изготовление и испытания не завершены. Характеристики, совместимость, комплектация, цена и дата выпуска не подтверждены.',
 'packages_k':'ПОНЯТНАЯ КОМПЛЕКТАЦИЯ', 'packages_h':'Комплект кальяна.<br><em>Отдельный проект HMD.</em>', 'packages_p':'Цены относятся только к традиционным комплектам. Электронная чаша, аккумуляторы и зарядная станция не включены.', 'classic':'Традиционный комплект кальяна', 'classic_items':['Корпус выбранной модели и колба','Шланг и мундштук','Традиционная чаша и подходящие соединения','Защитный кейс для модели'], 'classic_note':'Аксессуары, тип чаши и точная комплектация указываются в предложении. Уточните производство и сроки поставки.', 'hmdkit':'Smart HMD · Планируемый набор', 'kit_items':['Электронная чаша / нагревательный блок','Два сменных аккумуляторных картриджа','Зарядная станция','Кабель и адаптер питания'], 'kit_note':'Это план комплектации. Окончательные компоненты и количество определятся после испытаний. Продажа, оплата и обязательства по поставке пока не предлагаются.', 'package_cta':'Узнать о комплекте',
 'trade_k':'КАФЕ, ЛАУНЖИ И ОТЕЛИ', 'trade_h':'Коллекция<br><em>для вашего заведения.</em>', 'trade_p':'Обсудим модели, количество и дизайн. Предложения на традиционные комплекты оформляются отдельно от проекта Smart HMD.', 'trade_cta':'Обсудить проект',
 'faq':'Ответы на вопросы', 'faqs':[['Smart HMD уже продаётся?','Нет. Он ещё не изготовлен, разработка продолжается. Цена, срок поставки и подтверждённые характеристики не определены.'],['Электронная чаша включена в цену?','Нет. Цены относятся к традиционным комплектам. Smart HMD и его аккумуляторы/зарядка — отдельный проект.'],['На изображениях готовые изделия?','Это визуализации. Размеры, материалы и компоненты Smart HMD могут измениться при разработке.'],['Нужна оплата для запроса?','Нет. Запрос и подписка на новости разработки не требуют оплаты и не являются заказом или гарантией поставки.']],
 'form_h':'Чем мы можем помочь?', 'form_p':'Узнайте о традиционном комплекте или сообщите об интересе к новостям Smart HMD. Форма не оформляет заказ и не принимает оплату.', 'name':'Имя и фамилия', 'email':'Электронная почта', 'phone':'Телефон / WhatsApp', 'city':'Город / страна', 'interest':'Ваш интерес', 'note':'Сообщение', 'optional':'Необязательно', 'send':'Отправить запрос', 'success':'Ваш запрос получен.', 'summary':'Ваш запрос', 'classic_request':'Традиционный комплект · состав и поставка', 'hmd_request':'Smart HMD · только новости разработки', 'no_payment':'Без оплаты. Не является заказом или обязательством поставки.',
 'about_h':'Объединяемся<br><em>вокруг дизайна.</em>', 'about_p':'NARION — бренд дизайна кальянов из Стамбула. Мы рассматриваем дерево, металл и форму колбы как часть пространства. Наряду с коллекцией мы разрабатываем Smart HMD для электрического нагрева.', 'footer':'Кальяны с характером и Smart HMD в разработке.', 'rights':'Все права защищены.', 'visual_note':'Изображения представляют дизайн. Материалы, размеры и поставка подтверждаются в предложении.',
 'catalog_h':'Семнадцать силуэтов.<br><em>Найдите свой характер.</em>', 'filters':['Все модели','Модерн','Классика','Престиж','Технологии'], 'model_heading':'Характер дизайна', 'quote':'Уточнить комплектацию и поставку', 'model_note':'Цена традиционного кальяна. Smart HMD, аккумуляторы и зарядная станция не включены.', 'back':'К коллекции',
 'tech_h':'За дизайном.<br><em>Процесс разработки.</em>', 'tech_p':'Мы работаем над тепловым режимом, размещением питания и механической совместимостью. Визуализации не подтверждают готовность производства. Время работы, температура поверхности и совместимость будут опубликованы после испытаний.', 'parts_h':'Найдём<br><em>нужную деталь.</em>', 'parts_p':'Сообщите модель и нужную деталь. Мы проверим совместимость, наличие и цену.', 'future_h':'Новые материалы.<br><em>Новые возможности.</em>', 'future_p':'Полимерные колбы и новые материалы — будущие исследования, а не включённая опция текущих комплектов или подтверждённое производство.', 'compare_h':'Изучите модели<br><em>рядом друг с другом.</em>', 'guide_h':'Познакомьтесь<br><em>с NARION.</em>', 'demo':'Демонстрация интерфейса · Smart HMD ещё не изготовлен. Значения на экране не подтверждают характеристики устройства.',
}}

def img(name, alt, eager=False, cls=''):
    return f'<img class="{cls}" src="../gorsel/{name}" alt="{H(alt)}" loading="{"eager" if eager else "lazy"}" decoding="async"'+(' fetchpriority="high"' if eager else '')+'>'

def link(href, text, cls='button'):
    return f'<a class="{cls}" href="{H(href)}">{H(text)}</a>'

def price(m,t):
    return f'<div class="price"><span>{t["launch"]} · {t["from"]}</span><strong>{m[3]:,} ₺</strong><small>{t["vat"]} · {t["price_note"]}</small></div>'.replace(f'{m[3]:,}',f'{m[3]:,}'.replace(',','.'))

def card(m,t,lang):
    desc=m[4] if lang=='tr' else m[5] if lang=='en' else ''
    return f'<article class="product-card" data-category="{m[2]}"><a href="narion-{m[0]}.html" aria-label="NARION {m[1]}"><div class="product-photo">{img("model-narion-"+m[0]+".webp","NARION "+m[1])}</div><div class="product-caption"><span>NARION</span><h3>{m[1]}</h3>'+ (f'<p>{H(desc)}</p>' if desc else '')+f'</div></a>{price(m,t)}{link("narion-"+m[0]+".html",t["detail"],"text-link")}</article>'

def faq(t):
    return '<section class="section faq wrap"><h2>'+t['faq']+'</h2><div>'+''.join(f'<details><summary>{H(q)}</summary><p>{H(a)}</p></details>' for q,a in t['faqs'])+'</div></section>'

def packages(t, full=False):
    return f'''<section class="section wrap" id="paketler"><div class="section-heading"><div><span class="eyebrow">{t['packages_k']}</span><h2>{t['packages_h']}</h2></div><p>{t['packages_p']}</p></div><div class="package-grid"><article class="package-card"><span class="eyebrow">{t['collection']}</span><h3>{t['classic']}</h3><ul>{''.join('<li>'+H(x)+'</li>' for x in t['classic_items'])}</ul><p>{t['classic_note']}</p><div class="package-note">{t['price_note']}</div>{link('on-kayit.html',t['package_cta'])}</article><article class="package-card future"><span class="status">{t['dev']}</span><h3>{t['hmdkit']}</h3><ul>{''.join('<li>'+H(x)+'</li>' for x in t['kit_items'])}</ul><p>{t['kit_note']}</p>{link('on-kayit.html?model=SMART-HMD',t['notify'],'button subtle')}</article></div></section>'''

def hmd_panel(t):
    return f'''<section class="section wrap split" id="smart-hmd"><figure class="editorial-photo">{img('hmd-r2-tam-boy.webp','NARION Smart HMD')}<figcaption>{t['concept']} · {t['dev']}</figcaption></figure><div><span class="eyebrow">{t['hmd_k']}</span><h2>{t['hmd_h']}</h2><p class="lead">{t['hmd_p']}</p><p class="status-note">{t['hmd_status']}</p>{link('smart-hmd.html',t['hmd_cta'])}</div></section>'''

def home(t,lang):
    return f'''<section class="hero wrap"><div class="hero-intro"><span class="eyebrow">{t['hero_k']}</span><h1>{t['hero']}</h1></div><div class="hero-media"><a class="hero-hmd" href="smart-hmd.html"><span class="status">{t['dev']}</span>{img('hmd-r2-tam-boy.webp','NARION Smart HMD · '+t['dev'],True)}<div class="media-label"><strong>Smart HMD</strong><span>{t['concept']}</span></div></a><a class="hero-hookah" href="modeller.html">{img('hero-koza.webp','NARION KOZA',True)}<div class="media-label"><strong>KOZA</strong><span>{t['collection']}</span></div></a></div><div class="hero-copy"><p class="lead">{t['hero_p']}</p><div class="actions">{link('smart-hmd.html',t['hmd_cta'],'button gold')}{link('modeller.html',t['models_cta'])}</div><p class="hero-disclosure">{t['hero_note']}</p></div></section><section class="section wrap" id="koleksiyon"><div class="section-heading"><div><span class="eyebrow">{t['featured_k']}</span><h2>{t['featured_h']}</h2></div><div><p>{t['featured_p']}</p>{link('modeller.html',t['allmodels'],'text-link')}</div></div><div class="product-grid">{''.join(card(m,t,lang) for m in MODELS[:3])}</div></section>{hmd_panel(t)}{packages(t)}<section class="trade-band wrap"><div><span class="eyebrow">{t['trade_k']}</span><h2>{t['trade_h']}</h2></div><div><p>{t['trade_p']}</p>{link('b2b-kurumsal.html',t['trade_cta'])}</div></section>{faq(t)}'''

def catalog(t,lang,compare=False):
    filters=''.join(f'<button type="button" data-filter="{cat}" aria-pressed="{"true" if i==0 else "false"}">{H(label)}</button>' for i,(cat,label) in enumerate(zip(['all','modern','classic','prestige','technology'],t['filters'])))
    return f'''<section class="page-intro wrap"><span class="eyebrow">NARION · COLLECTION</span><h1>{t['compare_h'] if compare else t['catalog_h']}</h1><p class="lead">{t['featured_p']}</p><p class="status-note">{t['price_note']}</p></section><section class="wrap section collection-section"><div class="filters" aria-label="{H(t['collection'])}">{filters}</div><div class="product-grid collection-grid">{''.join(card(m,t,lang) for m in MODELS)}</div><p class="caption">{t['visual_note']}</p></section>{packages(t)}'''

def hmd(t,lang):
    features=''.join(f'<article><h3>{H(a)}</h3><p>{H(b)}</p></article>' for a,b in zip(t['hmd_features'],t['hmd_feature_notes']))
    return f'''<section class="hero wrap hmd-hero"><div class="hero-intro"><span class="status">{t['dev']}</span><h1>{t['hmd_h']}</h1></div><figure class="hero-media single-media">{img('hmd-r2-tam-boy.webp','NARION Smart HMD',True)}<figcaption>{t['concept']}</figcaption></figure><div class="hero-copy"><p class="lead">{t['hmd_p']}</p><p class="status-note">{t['hmd_status']}</p><div class="actions">{link('on-kayit.html?model=SMART-HMD',t['notify'],'button gold')}{link('modeller.html',t['models_cta'])}</div></div></section><section class="section wrap" id="kozsuz-isitma"><div class="section-heading"><h2>{t['planned']}</h2><p>{t['hmd_status']}</p></div><div class="feature-grid">{features}</div></section>{packages(t)}{faq(t)}'''

def model_page(m,t,lang):
    desc=m[4] if lang=='tr' else m[5] if lang=='en' else t['featured_p']
    return f'''<section class="wrap model-detail"><figure class="model-main-photo">{img('model-narion-'+m[0]+'.webp','NARION '+m[1],True)}<figcaption>{t['concept']}</figcaption></figure><div class="model-copy"><span class="eyebrow">{t['collection']}</span><h1>NARION<br><em>{m[1]}</em></h1><p class="lead">{H(desc)}</p>{price(m,t)}<p class="status-note">{t['model_note']}</p><div class="actions">{link('on-kayit.html?model='+quote(m[1]),t['quote'],'button gold')}{link('modeller.html',t['back'])}</div><p class="caption">{t['visual_note']}</p></div></section>{packages(t)}<section class="section wrap"><div class="section-heading"><h2>{t['collection']}</h2>{link('modeller.html',t['allmodels'],'text-link')}</div><div class="product-grid">{''.join(card(x,t,lang) for x in MODELS[:4] if x[0]!=m[0])[:100000]}</div></section>'''

def form_page(t,lang,b2b=False):
    options=''.join(f'<option value="{H(m[1])}">NARION {H(m[1])}</option>' for m in MODELS)+f'<option value="SMART-HMD">Smart HMD · {t["dev"]}</option>'
    return f'''<section class="page-intro wrap"><span class="eyebrow">NARION · {t['contact']}</span><h1>{t['trade_h'] if b2b else t['form_h']}</h1><p class="lead">{t['trade_p'] if b2b else t['form_p']}</p></section><section class="wrap section form-layout"><div><form id="enquiry-form" data-narion="{'b2b' if b2b else 'on-kayit'}" data-basari="form-success"><div class="honeypot" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><div class="field-grid"><div class="field"><label for="cust-name">{t['name']} *</label><input id="cust-name" name="f_ad" autocomplete="name" required maxlength="120"></div><div class="field"><label for="cust-email">{t['email']} *</label><input id="cust-email" type="email" name="f_eposta" autocomplete="email" required maxlength="200"></div><div class="field"><label for="cust-phone">{t['phone']} · {t['optional']}</label><input id="cust-phone" type="tel" name="f_tel" autocomplete="tel" maxlength="50"></div><div class="field"><label for="cust-city">{t['city']} · {t['optional']}</label><input id="cust-city" name="f_sehir" autocomplete="address-level2" maxlength="120"></div></div><div class="field"><label for="cust-model">{t['interest']}</label><select id="cust-model" name="f_model">{options}</select></div><input type="hidden" id="cust-package" name="f_paket" value="{H(t['classic_request'])}"><div class="field"><label for="cust-note">{t['note']} · {t['optional']}</label><textarea id="cust-note" name="f_not" rows="4" maxlength="3000"></textarea></div><p class="status-note">{t['no_payment']}</p><button class="button gold" type="submit">{t['send']}</button></form><div id="form-success" class="success" role="status" hidden><h2>{t['success']}</h2><p>{t['no_payment']}</p></div></div><aside class="enquiry-summary"><span class="eyebrow">{t['summary']}</span><h2 id="summary-model">NARION KOZA</h2><img id="summary-image" src="../gorsel/model-narion-koza.webp" alt="NARION KOZA"><p id="summary-package">{t['classic_request']}</p><p id="summary-status">{t['model_note']}</p><p class="caption">{t['concept']}</p></aside></section>'''

def simple_page(t,lang,kind):
    keys={'hakkinda':('about_h','about_p'),'teknoloji':('tech_h','tech_p'),'parcalar':('parts_h','parts_p'),'yedek-parca':('parts_h','parts_p'),'sonraki-proje':('future_h','future_p'),'nargile-rehberi':('guide_h','hmd_status')}
    a,b=keys.get(kind,('about_h','about_p'))
    photo='hmd-r2-tam-boy.webp' if kind in ['teknoloji','nargile-rehberi'] else 'hero-koza.webp'
    return f'''<section class="page-intro wrap"><span class="eyebrow">NARION · İSTANBUL</span><h1>{t[a]}</h1><p class="lead">{t[b]}</p></section><section class="section wrap split"><figure class="editorial-photo">{img(photo,'NARION',True)}<figcaption>{t['concept']}</figcaption></figure><div><h2>{t['packages_h']}</h2><p>{t['packages_p']}</p><p>{t['hmd_status']}</p><div class="actions">{link('modeller.html',t['models_cta'])}{link('on-kayit.html',t['contact'],'button gold')}</div></div></section>{faq(t)}'''

def layout(body,t,lang,page,title):
    direction='rtl' if lang=='ar' else 'ltr'
    active='smart-hmd.html' if page=='smart-hmd.html' else 'modeller.html' if page.startswith('narion-') or page in ['modeller.html','karsilastirma.html','katalog.html'] else page
    nav=''.join(f'<a href="{href}"'+(' aria-current="page"' if href==active else '')+'>'+label+'</a>' for href,label in zip(['smart-hmd.html','modeller.html','paketler.html','hakkinda.html'],t['nav']))
    langs=''.join(f'<a href="../{l}/{page}" lang="{l}"'+(' aria-current="page"' if l==lang else '')+'>'+l.upper()+'</a>' for l in COPY)
    canon=f'https://narionhookah.com/{lang}/{page}'
    desc=t['footer']+' '+t['price_note']
    schema={'@context':'https://schema.org','@type':'WebPage','name':title,'description':desc,'url':canon,'inLanguage':lang}
    wa='https://wa.me/905467331184?text='+quote(t['contact']+' · NARION '+t['collection'])
    return f'''<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="google-site-verification" content="ZBnBrJ7QAANM_LRdDdd3FEn5Pat1eYhA0RSXlYCmXBE"><title>{H(title)}</title><meta name="description" content="{H(desc)}"><link rel="canonical" href="{canon}">{''.join(f'<link rel="alternate" hreflang="{l}" href="https://narionhookah.com/{l}/{page}">' for l in COPY)}<link rel="alternate" hreflang="x-default" href="https://narionhookah.com/tr/{page}"><meta property="og:type" content="website"><meta property="og:site_name" content="NARION"><meta property="og:title" content="{H(title)}"><meta property="og:description" content="{H(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="https://narionhookah.com/gorsel/hmd-r2-tam-boy.webp"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="../logo/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../assets/premium.css?v={VERSION}"><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script><script async src="https://www.googletagmanager.com/gtag/js?id=G-ZJZ819TVPE"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-ZJZ819TVPE');</script></head><body><a class="skip" href="#main">{t['skip']}</a><header class="site-header"><div class="header-inner wrap"><a class="brand" href="index.html" aria-label="NARION"><img src="../logo/favicon.svg" alt="" width="30" height="30"><span>NARION</span></a><button class="menu-toggle" aria-expanded="false" aria-controls="main-nav">{t['menu']}<span aria-hidden="true">☰</span></button><div class="header-nav" id="main-nav"><nav aria-label="{t['menu']}">{nav}</nav><div class="languages" aria-label="Language">{langs}</div>{link('on-kayit.html',t['contact'],'button header-contact')}</div></div></header><main id="main">{body}</main><footer class="site-footer"><div class="wrap footer-grid"><div><a class="brand" href="index.html">NARION</a><p>{t['footer']}</p><span>İSTANBUL</span></div><div><h2>{t['collection']}</h2><a href="modeller.html">{t['allmodels']}</a><a href="paketler.html">{t['nav'][2]}</a><a href="parcalar.html">{t['parts_h'].replace('<br>',' ').replace('<em>','').replace('</em>','')}</a></div><div><h2>Smart HMD</h2><a href="smart-hmd.html">{t['dev']}</a><a href="teknoloji.html">{t['planned']}</a><a href="b2b-kurumsal.html">{t['trade_k']}</a></div><div><h2>{t['contact']}</h2><a href="mailto:info@narionhookah.com">info@narionhookah.com</a><a href="tel:+905467331184">+90 546 733 1184</a><a href="{wa}" target="_blank" rel="noopener">WhatsApp</a></div></div><div class="wrap footer-bottom"><span>© 2026 NARION · {t['rights']}</span><span>{t['concept']}</span></div></footer><a class="whatsapp" href="{wa}" target="_blank" rel="noopener" aria-label="WhatsApp · {t['contact']}"><span aria-hidden="true">◉</span><span>WhatsApp</span></a><script src="../assets/premium.js?v={VERSION}" defer></script>{'<script src="../assets/form.js?v='+VERSION+'" defer></script>' if page in ['on-kayit.html','b2b-kurumsal.html','distributorluk.html'] else ''}<script src="../assets/ga4-events.js?v=1" defer></script></body></html>'''

def build():
    for lang,t in COPY.items():
        pages={
          'index.html':(home(t,lang),'NARION · Smart HMD & '+t['collection']),
          'smart-hmd.html':(hmd(t,lang),'NARION Smart HMD · '+t['dev']),
          'modeller.html':(catalog(t,lang),'NARION · '+t['collection']),
          'karsilastirma.html':(catalog(t,lang,True),'NARION · '+t['collection']),
          'katalog.html':(catalog(t,lang),'NARION · Collection'),
          'paketler.html':('<section class="page-intro wrap"><span class="eyebrow">NARION</span><h1>'+t['nav'][2]+'</h1></section>'+packages(t,True)+faq(t),'NARION · '+t['nav'][2]),
          'on-kayit.html':(form_page(t,lang),'NARION · '+t['contact']),
          'b2b-kurumsal.html':(form_page(t,lang,True),'NARION · '+t['trade_k']),
          'distributorluk.html':(form_page(t,lang,True),'NARION · '+t['trade_k']),
        }
        for kind in ['hakkinda','teknoloji','parcalar','yedek-parca','sonraki-proje','nargile-rehberi']:
            pages[kind+'.html']=(simple_page(t,lang,kind),'NARION · '+t['nav'][3] if kind=='hakkinda' else 'NARION · '+t['guide_h'].replace('<br>',' ').replace('<em>','').replace('</em>',''))
        # Retain existing search landing URLs while correcting outdated HMD sales claims.
        for filename in ['smart-hmd-vs-komur.html','lounge-komursuz-sistem-roi.html','316l-celik-nargile-rehberi.html','smart-hmd-vs-charcoal.html','commercial-lounge-coal-free-roi.html','stainless-steel-316l-hookah-guide.html']:
            old=ROOT/lang/filename
            if old.exists():
                original_title=re.search(r'<title>(.*?)</title>',old.read_text(),re.S)
                title='NARION · '+t['planned']
                kind='teknoloji' if 'hmd-vs' in filename else 'nargile-rehberi'
                pages[filename]=(simple_page(t,lang,kind),title)
        for filename in ['gelecek-koleksiyon.html','narion-kaval.html','narion-cinar.html']:
            if (ROOT/lang/filename).exists():
                pages[filename]=(catalog(t,lang),'NARION · '+t['collection'])
        for m in MODELS: pages['narion-'+m[0]+'.html']=(model_page(m,t,lang),'NARION '+m[1]+' · '+t['from'])
        for page,(body,title) in pages.items():
            markup=layout(body,t,lang,page,title)
            for other in COPY:
                if page!='paketler.html' and not (ROOT/other/page).exists():
                    markup=markup.replace(f'href="../{other}/{page}"',f'href="../{other}/nargile-rehberi.html"')
                    markup=markup.replace(f'<link rel="alternate" hreflang="{other}" href="https://narionhookah.com/{other}/{page}">','')
            if not (ROOT/'tr'/page).exists() and page!='paketler.html':
                markup=markup.replace(f'<link rel="alternate" hreflang="x-default" href="https://narionhookah.com/tr/{page}">','')
            if page in ['b2b-kurumsal.html','distributorluk.html']:
                markup=markup.replace(t['phone']+' · '+t['optional'],t['phone']+' *').replace('id="cust-phone" type="tel"','id="cust-phone" required type="tel"')
                business={'tr':['İşletme adı','İlgilendiğiniz takım adedi'],'en':['Business name','Number of sets of interest'],'ar':['اسم المنشأة','عدد الأطقم المطلوبة'],'ru':['Название заведения','Количество комплектов']}[lang]
                extra=f'<div class="field-grid"><div class="field"><label for="business-name">{business[0]}</label><input id="business-name" name="f_isletme" autocomplete="organization" maxlength="180"></div><div class="field"><label for="business-count">{business[1]}</label><input id="business-count" name="f_masa" type="number" min="1" max="10000" inputmode="numeric"></div></div>'
                markup=markup.replace('<input type="hidden" id="cust-package"',extra+'<input type="hidden" id="cust-package"')
            # Keep generated HTML readable for future maintenance and review.
            markup=re.sub(r'><', '>\n<', markup)
            (ROOT/lang/page).write_text(markup,encoding='utf-8')
        # Keep existing app and 3D functionality, but label all simulations as pre-production.
        for page in ['connect.html','uc-boyut.html']:
            p=ROOT/lang/page
            if not p.exists():continue
            s=p.read_text()
            s=re.sub(r'<aside class="development-banner".*?</aside>','',s,flags=re.S)
            s=re.sub(r'<script[^>]+src=["\'][^"\']*prices\.js[^>]*></script>','',s)
            s=re.sub(r'(<body\b[^>]*>)',r'\1'+f'<aside class="development-banner" role="note" style="padding:16px;background:#292319;color:#f4e5c0;font:16px/1.5 system-ui;text-align:center">{H(t["demo"])} <a href="smart-hmd.html" style="color:inherit">Smart HMD</a></aside>',s,count=1)
            p.write_text(s)
    # Root URLs remain valid, with canonical locale pages rather than obsolete sales copy.
    for p in ROOT.glob('*.html'):
        if (ROOT/'tr'/p.name).exists():
            url='tr/'+p.name
            p.write_text(f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url={url}"><link rel="canonical" href="https://narionhookah.com/{url}"><title>NARION</title></head><body><a href="{url}">NARION</a></body></html>')
    # Discovery metadata must reflect development status as well as visible copy.
    (ROOT/'llms.txt').write_text('# NARION\n\nNARION presents a 17-model traditional hookah design collection. Published prices refer only to traditional hookah sets and exclude Smart HMD, batteries and charging equipment.\n\nSmart HMD is an electric heating development project. It has not yet been manufactured. Performance, compatibility, final package, price and release date are unconfirmed. Enquiries do not constitute orders.\n\n- [Collection](https://narionhookah.com/tr/modeller.html)\n- [Smart HMD development](https://narionhookah.com/tr/smart-hmd.html)\n- [Packages](https://narionhookah.com/tr/paketler.html)\n- [Contact](https://narionhookah.com/tr/on-kayit.html)\n')
    sitemap=ROOT/'sitemap.xml'
    s=sitemap.read_text()
    for l in COPY:
        url=f'https://narionhookah.com/{l}/paketler.html'
        if url not in s:s=s.replace('</urlset>',f'<url><loc>{url}</loc><lastmod>2026-12-01</lastmod></url></urlset>')
    sitemap.write_text(s)
    print('Generated premium pages in four languages; preserved form service and app/viewer code.')

if __name__=='__main__': build()
