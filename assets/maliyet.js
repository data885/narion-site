/* NARION Smart HMD — pazara göre örnek maliyet hesabı.
   Her pazarın fiyatları o ülkenin kendi piyasasından alınan Aralık 2026 örnek varsayımlarıdır;
   kurla çevrilmez. Smart HMD henüz üretilmedi: hiçbir değer test sonucu veya garanti değildir. */
(function (root) {
  "use strict";

  // Fiziksel varsayımlar (tüm pazarlarda aynı)
  var F = {
    kupKg: 1 / 72,          // 26 mm küp köz ≈ 72 küp/kg
    evKup: 8,               // evde seans başı köz
    loKup: 8.5,             // lounge'da seans başı köz
    cezveKwh: 0.67,         // evde 1000 W köz cezvesi, seansta 2 yakma
    ocakKwh: 0.5,           // lounge'da sanayi tipi köz ocağı payı
    hmdKwh: 0.09,           // 72 Wh batarya ÷ %82 şarj verimi
    tutKlasik: 22,          // g/seans
    tutHedef: 13,           // g/seans (pod hedefi, test edilmedi)
    yipranmaYil: 0.10       // filo yatırımının yıllık yıpranma rezervi
  };

  // Pazar fiyatları — yerel para birimiyle, o pazarın kendi rakamları.
  var PAZAR = {
    TRY: { ad: "Türkiye", kod: "TRY", ondalik: 2,
      elekEv: 3.24, elekIs: 5.0, kozEv: 400, kozIs: 200, tutEv: 2200, tutIs: 1600,
      personel: 45000, masaBasi: 17000, pilSeans: 1.5, riskEvAy: 300, riskIsSeans: 6,
      tutMin: 800, tutMax: 4000, tutAdim: 50 },
    AED: { ad: "BAE", kod: "AED", ondalik: 2,
      elekEv: 0.38, elekIs: 0.40, kozEv: 35, kozIs: 25, tutEv: 314, tutIs: 250,
      personel: 5000, masaBasi: 1500, pilSeans: 0.11, riskEvAy: 35, riskIsSeans: 0.55,
      tutMin: 120, tutMax: 500, tutAdim: 10 },
    SAR: { ad: "Suudi Arabistan", kod: "SAR", ondalik: 2,
      elekEv: 0.18, elekIs: 0.20, kozEv: 30, kozIs: 22, tutEv: 300, tutIs: 240,
      personel: 4500, masaBasi: 1550, pilSeans: 0.11, riskEvAy: 35, riskIsSeans: 0.55,
      tutMin: 120, tutMax: 500, tutAdim: 10 },
    RUB: { ad: "Rusya", kod: "RUB", ondalik: 2,
      elekEv: 9.5, elekIs: 12, kozEv: 1000, kozIs: 750, tutEv: 12000, tutIs: 9000,
      personel: 85000, masaBasi: 34000, pilSeans: 2.4, riskEvAy: 800, riskIsSeans: 12,
      tutMin: 4000, tutMax: 18000, tutAdim: 250 },
    EUR: { ad: "Almanya", kod: "EUR", ondalik: 2,
      elekEv: 0.38, elekIs: 0.30, kozEv: 8, kozIs: 6, tutEv: 144, tutIs: 110,
      personel: 2900, masaBasi: 360, pilSeans: 0.03, riskEvAy: 9, riskIsSeans: 0.14,
      tutMin: 60, tutMax: 240, tutAdim: 5 },
    USD: { ad: "ABD", kod: "USD", ondalik: 2,
      elekEv: 0.17, elekIs: 0.13, kozEv: 10, kozIs: 7, tutEv: 60, tutIs: 45,
      personel: 3400, masaBasi: 400, pilSeans: 0.03, riskEvAy: 10, riskIsSeans: 0.15,
      tutMin: 20, tutMax: 120, tutAdim: 5 },
    BRL: { ad: "Brezilya", kod: "BRL", ondalik: 2,
      elekEv: 1.00, elekIs: 0.95, kozEv: 40, kozIs: 15, tutEv: 500, tutIs: 280,
      personel: 3500, masaBasi: 2200, pilSeans: 0.16, riskEvAy: 55, riskIsSeans: 0.80,
      tutMin: 100, tutMax: 700, tutAdim: 20 }
  };

  var OLCEK = [[10, 40, 1], [20, 75, 2], [30, 100, 2], [60, 220, 4]];

  var YEREL = "tr-TR", DIL = "tr";
  var YERELLER = { tr: "tr-TR", en: "en-US", ar: "en-US", ru: "ru-RU", pt: "pt-BR" };
  var ADLAR = {
    en: { TRY: "Türkiye", AED: "UAE", SAR: "Saudi Arabia", RUB: "Russia", EUR: "Germany", USD: "USA", BRL: "Brazil" },
    ar: { TRY: "تركيا", AED: "الإمارات", SAR: "السعودية", RUB: "روسيا", EUR: "ألمانيا", USD: "الولايات المتحدة", BRL: "البرازيل" },
    ru: { TRY: "Турция", AED: "ОАЭ", SAR: "Саудовская Аравия", RUB: "Россия", EUR: "Германия", USD: "США", BRL: "Бразилия" },
    pt: { TRY: "Turquia", AED: "Emirados Árabes", SAR: "Arábia Saudita", RUB: "Rússia", EUR: "Alemanha", USD: "EUA", BRL: "Brasil" }
  };
  function dilAyarla(d) { DIL = YERELLER[d] ? d : "tr"; YEREL = YERELLER[DIL]; }
  function pazarAdi(p) { return (ADLAR[DIL] && ADLAR[DIL][p.kod]) || p.ad; }
  function para(p, n, ondalikZorla) {
    var d = ondalikZorla == null ? (Math.abs(n) >= 100 ? 0 : p.ondalik) : ondalikZorla;
    return new Intl.NumberFormat(YEREL, { style: "currency", currency: p.kod, currencyDisplay: (DIL === "pt" && p.kod === "USD") ? "symbol" : "narrowSymbol",
      minimumFractionDigits: d, maximumFractionDigits: d }).format(n);
  }
  function sayi(n, d) {
    return new Intl.NumberFormat(YEREL, { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }).format(n);
  }

  /* Ev hesabı: ayda `seans` seans. */
  function ev(p, seans, riskDahil) {
    var kozSeans = F.evKup * F.kupKg * p.kozEv;
    var cezveSeans = F.cezveKwh * p.elekEv;
    var sarjSeans = F.hmdKwh * p.elekEv;
    var tutK = F.tutKlasik / 1000 * p.tutEv, tutH = F.tutHedef / 1000 * p.tutEv;
    var r = {
      kozSeans: kozSeans, sarjSeans: sarjSeans,
      koz: kozSeans * seans, cezve: cezveSeans * seans, sarj: sarjSeans * seans,
      tutK: tutK * seans, tutH: tutH * seans,
      risk: riskDahil ? p.riskEvAy * seans / 30 : 0,
      pil: p.pilSeans * seans
    };
    r.topK = r.koz + r.cezve + r.tutK + r.risk;
    r.topH = r.sarj + r.tutH + r.pil;
    r.net = r.topK - r.topH;
    r.dogrudan = r.net - r.risk;
    return r;
  }

  /* Lounge hesabı: günde `gunluk` seans, `tutKg` toptan tütün fiyatı, `personel` közcü. */
  function lounge(p, gunluk, tutKg, personel, masaSayisi) {
    var ay = gunluk * 30;
    var masa = masaSayisi || Math.max(6, Math.round(gunluk * 0.3));
    var capex = masa * p.masaBasi;
    var r = {
      seansAy: ay, masa: masa, capex: capex,
      kozSeans: F.loKup * F.kupKg * p.kozIs,
      ocakSeans: F.ocakKwh * p.elekIs,
      elekSeans: F.hmdKwh * p.elekIs,
      tutKSeans: F.tutKlasik / 1000 * tutKg,
      tutHSeans: F.tutHedef / 1000 * tutKg,
      pilSeans: p.pilSeans,
      yipAy: capex * F.yipranmaYil / 12
    };
    r.yipSeans = r.yipAy / ay;
    r.koz = r.kozSeans * ay; r.ocak = r.ocakSeans * ay; r.elek = r.elekSeans * ay;
    r.tutK = r.tutKSeans * ay; r.tutH = r.tutHSeans * ay;
    r.isK = personel * p.personel; r.isH = r.isK * 0.5;
    r.risk = p.riskIsSeans * ay;
    r.pil = r.pilSeans * ay;
    r.pilYip = r.pil + r.yipAy;
    r.enerjiFark = r.koz + r.ocak + r.risk - r.elek;
    r.tutFark = r.tutK - r.tutH;
    r.isFark = r.isK - r.isH;
    r.topK = r.koz + r.ocak + r.tutK + r.isK + r.risk;
    r.topH = r.elek + r.tutH + r.isH + r.pilYip;
    r.net = Math.max(0, r.topK - r.topH);
    r.geriDonus = r.net > 0 ? capex / r.net : null;
    r.kozKgAy = F.loKup * F.kupKg * ay;
    r.tutKgFarkAy = (F.tutKlasik - F.tutHedef) * ay / 1000;
    r.sTopK = r.kozSeans + r.ocakSeans + r.tutKSeans;
    r.sTopH = r.elekSeans + r.tutHSeans + r.pilSeans + r.yipSeans;
    return r;
  }

  /* Ziyaretçinin ülkesi: önce saat dilimi, sonra tarayıcı dilinin bölgesi.
     Yalnız hesabı olan pazarlar döner; bilinmeyen ülkede sayfa dilinin varsayılanı kalır. */
  var EURO = "AT BE CY DE EE ES FI FR GR HR IE IT LT LU LV MT NL PT SI SK".split(" ");
  var BOLGE = { TR: "TRY", AE: "AED", SA: "SAR", RU: "RUB", US: "USD", BR: "BRL" };
  EURO.forEach(function (u) { BOLGE[u] = "EUR"; });
  var ABD_SD = /^(America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Boise|Juneau|Sitka|Nome|Adak|Metlakatla|Yakutat|Menominee|Indiana\/.*|Kentucky\/.*|North_Dakota\/.*)|Pacific\/Honolulu)$/;
  var BR_SD = /^America\/(Sao_Paulo|Fortaleza|Recife|Bahia|Belem|Manaus|Cuiaba|Campo_Grande|Porto_Velho|Boa_Vista|Rio_Branco|Maceio|Araguaina|Santarem|Noronha|Eirunepe)$/;
  var RU_SD = /^(Europe\/(Moscow|Samara|Volgograd|Kaliningrad|Kirov|Astrakhan|Saratov|Ulyanovsk)|Asia\/(Yekaterinburg|Omsk|Novosibirsk|Barnaul|Tomsk|Novokuznetsk|Krasnoyarsk|Irkutsk|Chita|Yakutsk|Khandyga|Vladivostok|Ust-Nera|Magadan|Sakhalin|Srednekolymsk|Kamchatka|Anadyr))$/;
  var AB_SD = { "Europe/Berlin": "DE", "Europe/Paris": "FR", "Europe/Madrid": "ES", "Europe/Rome": "IT", "Europe/Amsterdam": "NL",
    "Europe/Brussels": "BE", "Europe/Vienna": "AT", "Europe/Lisbon": "PT", "Europe/Dublin": "IE", "Europe/Helsinki": "FI",
    "Europe/Athens": "GR", "Europe/Luxembourg": "LU", "Europe/Bratislava": "SK", "Europe/Ljubljana": "SI", "Europe/Tallinn": "EE",
    "Europe/Riga": "LV", "Europe/Vilnius": "LT", "Europe/Zagreb": "HR", "Europe/Malta": "MT", "Asia/Nicosia": "CY", "Atlantic/Madeira": "PT",
    "Atlantic/Azores": "PT", "Atlantic/Canary": "ES" };
  function ulkePazari() {
    try {
      var sd = Intl.DateTimeFormat().resolvedOptions().timeZone || "";
      if (sd === "Europe/Istanbul" || sd === "Asia/Istanbul") return "TRY";
      if (sd === "Asia/Dubai") return "AED";
      if (sd === "Asia/Riyadh") return "SAR";
      if (RU_SD.test(sd)) return "RUB";
      if (BR_SD.test(sd)) return "BRL";
      if (ABD_SD.test(sd)) return "USD";
      if (AB_SD[sd]) return "EUR";
    } catch (e) {}
    try {
      var diller = (navigator.languages && navigator.languages.length) ? navigator.languages : [navigator.language || ""];
      for (var i = 0; i < diller.length; i++) {
        var b = String(diller[i]).split("-")[1];
        if (b && BOLGE[b.toUpperCase()]) return BOLGE[b.toUpperCase()];
      }
    } catch (e) {}
    return null;
  }

  /* Sayfadaki data-m anahtarlarının metinleri. */
  function degerler(kod, dil) {
    if (dil) dilAyarla(dil);
    var p = PAZAR[kod] || PAZAR.TRY;
    var m = function (n) { return para(p, n); };
    var mk = function (n) { return para(p, n, p.ondalik); };
    var e = ev(p, 30, true);
    var L = lounge(p, 100, p.tutIs, 2);
    var v = {
      pazar: pazarAdi(p), kod: p.kod,
      v_elekEv: mk(p.elekEv), v_elekIs: mk(p.elekIs), v_kozEv: m(p.kozEv), v_kozIs: m(p.kozIs),
      v_tutEv: m(p.tutEv), v_tutIs: m(p.tutIs), v_personel: m(p.personel), v_masa: m(p.masaBasi),
      ev_sarj_seans: mk(e.sarjSeans), ev_koz_seans: mk(e.kozSeans),
      ev_koz: m(e.koz), ev_sarj: m(e.sarj), ev_koz_fark: "+" + m(e.koz - e.sarj),
      ev_cezve: m(e.cezve), ev_tutK: m(e.tutK), ev_tutH: m(e.tutH), ev_tut_fark: "+" + m(e.tutK - e.tutH),
      ev_risk: m(e.risk), ev_pil: m(e.pil), ev_pil_fark: "−" + m(e.pil),
      ev_topK: m(e.topK), ev_topH: m(e.topH), ev_net_ay: "+" + m(e.net), ev_net_yil: "+" + m(e.net * 12),
      lo_enerji_fark: "+" + m(L.enerjiFark), lo_tut_fark: "+" + m(L.tutFark), lo_is_fark: "+" + m(L.isFark),
      lo_pilyip: "−" + m(L.pilYip), lo_net_ay: "+" + m(L.net), lo_net_yil: "+" + m(L.net * 12),
      lo_capex: m(L.capex), lo_masa: sayi(L.masa), lo_geri: L.geriDonus ? sayi(L.geriDonus, 1) : "—",
      a_koz: m(L.koz), a_elek: m(L.elek), a_koz_fark: "+" + m(L.koz - L.elek),
      a_tutK: m(L.tutK), a_tutH: m(L.tutH), a_ocak: m(L.ocak), a_isK: m(L.isK), a_isH: m(L.isH),
      a_risk: m(L.risk), a_pil: m(L.pil), a_yip: m(L.yipAy), a_topK: m(L.topK), a_topH: m(L.topH),
      s_kozocak: mk(L.kozSeans + L.ocakSeans),
      s_koz: mk(L.kozSeans), s_elek: mk(L.elekSeans), s_ocak: mk(L.ocakSeans),
      s_tutK: mk(L.tutKSeans), s_tutH: mk(L.tutHSeans), s_tut_fark: mk(L.tutKSeans - L.tutHSeans),
      s_pilyip: mk(L.pilSeans + L.yipSeans),
      s_topK: mk(L.sTopK), s_topH: mk(L.sTopH), s_fark: "+" + mk(L.sTopK - L.sTopH),
      s_yuzde: sayi((1 - L.sTopH / L.sTopK) * 100)
    };
    // masa ölçeği tablosu: [masa, günlük seans, közcü]
    OLCEK.forEach(function (o, i) {
      var r = lounge(p, o[1], p.tutIs, o[2], o[0]);
      v["o" + i + "_capex"] = m(r.capex); v["o" + i + "_masa"] = m(p.masaBasi);
      v["o" + i + "_topK"] = m(r.topK); v["o" + i + "_topH"] = m(r.topH);
      v["o" + i + "_net"] = "+" + m(r.net); v["o" + i + "_yil"] = "+" + m(r.net * 12);
      v["o" + i + "_geri"] = r.geriDonus ? sayi(r.geriDonus, 1) : "—";
    });
    return v;
  }

  var api = { PAZAR: PAZAR, F: F, ev: ev, lounge: lounge, degerler: degerler, para: para, sayi: sayi,
    dilAyarla: dilAyarla, VARSAYILAN: { tr: "TRY", en: "USD", ar: "AED", ru: "RUB", pt: "BRL" }, ulkePazari: ulkePazari };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
  root.NarionMaliyet = api;

  /* ---------------- Tarayıcı tarafı ---------------- */
  var lang = (document.documentElement.lang || "tr").slice(0, 2);
  dilAyarla(lang);
  var secili = ulkePazari() || api.VARSAYILAN[DIL] || "TRY";

  // Hesaplayıcıların ekrana yazdığı etiketler
  var METIN = {
    tr: { ay: " / Ay", yil: " / Yıl", ayK: "/Ay", saatYil: " Saat / Yıl", kgKoz: " kg Köz + ", kgTutYil: " kg Tütün / Yıl",
      tonKoz: " Ton Köz + ", seansGun: " Seans / Gün", personel: " Personel (Net +", masa: " Masa) • ~", ayKisa: " Ay", kgAy: " kg/Ay",
      haftada: function (h, g, a) { return "Haftada " + h + " Kez" + (g ? " (Günde " + g + ")" : "") + " (" + a + " Seans/Ay)"; },
      riskEvet: "Evet (Örnek Risk Payı Dahil)", riskHayir: "Hayır (Yalnız Köz, Cezve ve Tütün)",
      waEv: function (p, h, y) { return "Merhaba NARION, ev kullanıcısı örnek hesabında (" + p + ") haftada " + h + " seans için yıllık ~" + y + " örnek fark hesapladım. Smart HMD lansmanı hakkında bilgi almak istiyorum."; },
      waIs: function (p, g, m, c, n) { return "Merhaba NARION, Smart HMD filo ön talebi bırakmak istiyorum (" + p + ", " + g + " seans/gün, ~" + m + " masa, ~" + c + " örnek filo, +" + n + "/ay örnek net fark)."; } },
    en: { ay: " / mo", yil: " / yr", ayK: "/mo", saatYil: " hours / yr", kgKoz: " kg charcoal + ", kgTutYil: " kg tobacco / yr",
      tonKoz: " t charcoal + ", seansGun: " sessions / day", personel: " staff (net +", masa: " tables) • ~", ayKisa: " mo", kgAy: " kg/mo",
      haftada: function (h, g, a) { return h + " times a week" + (g ? " (" + g + " a day)" : "") + " (" + a + " sessions/mo)"; },
      riskEvet: "Yes (example risk allowance included)", riskHayir: "No (charcoal, heater and tobacco only)",
      waEv: function (p, h, y) { return "Hello NARION, in the home example calculation (" + p + ") I got ~" + y + " yearly difference for " + h + " sessions a week. I would like information about the Smart HMD launch."; },
      waIs: function (p, g, m, c, n) { return "Hello NARION, I would like to leave a Smart HMD fleet pre-request (" + p + ", " + g + " sessions/day, ~" + m + " tables, ~" + c + " example fleet, +" + n + "/mo example net difference)."; } },
    ar: { ay: " / شهر", yil: " / سنة", ayK: "/شهر", saatYil: " ساعة / سنة", kgKoz: " كغ فحم + ", kgTutYil: " كغ تبغ / سنة",
      tonKoz: " طن فحم + ", seansGun: " جلسة / يوم", personel: " موظف (صافي +", masa: " طاولة) • ~", ayKisa: " شهر", kgAy: " كغ/شهر",
      haftada: function (h, g, a) { return h + " مرات أسبوعياً" + (g ? " (" + g + " يومياً)" : "") + " (" + a + " جلسة/شهر)"; },
      riskEvet: "نعم (مع هامش مخاطر توضيحي)", riskHayir: "لا (الفحم والسخان والتبغ فقط)",
      waEv: function (p, h, y) { return "مرحباً NARION، في الحساب التوضيحي للاستخدام المنزلي (" + p + ") ظهر فرق سنوي يقارب " + y + " لعدد " + h + " جلسات أسبوعياً. أرغب في معرفة المزيد عن إطلاق Smart HMD."; },
      waIs: function (p, g, m, c, n) { return "مرحباً NARION، أرغب في تقديم طلب مسبق لأسطول Smart HMD (" + p + "، " + g + " جلسة/يوم، ~" + m + " طاولة، أسطول توضيحي ~" + c + "، فرق صافٍ توضيحي +" + n + "/شهر)."; } },
    ru: { ay: " / мес.", yil: " / год", ayK: "/мес.", saatYil: " ч / год", kgKoz: " кг угля + ", kgTutYil: " кг табака / год",
      tonKoz: " т угля + ", seansGun: " сеансов / день", personel: " сотр. (чистыми +", masa: " столов) • ~", ayKisa: " мес.", kgAy: " кг/мес.",
      haftada: function (h, g, a) { return h + " раз в неделю" + (g ? " (" + g + " в день)" : "") + " (" + a + " сеансов/мес.)"; },
      riskEvet: "Да (с примерным резервом рисков)", riskHayir: "Нет (только уголь, плитка и табак)",
      waEv: function (p, h, y) { return "Здравствуйте, NARION! В примерном домашнем расчёте (" + p + ") для " + h + " сеансов в неделю годовая разница около " + y + ". Хочу узнать о запуске Smart HMD."; },
      waIs: function (p, g, m, c, n) { return "Здравствуйте, NARION! Хочу оставить предварительную заявку на парк Smart HMD (" + p + ", " + g + " сеансов/день, ~" + m + " столов, примерный парк ~" + c + ", примерная чистая разница +" + n + "/мес.)."; } },
    pt: { ay: " / mês", yil: " / ano", ayK: "/mês", saatYil: " horas / ano", kgKoz: " kg de carvão + ", kgTutYil: " kg de tabaco / ano",
      tonKoz: " t de carvão + ", seansGun: " sessões / dia", personel: " pessoas (líquido +", masa: " mesas) • ~", ayKisa: " meses", kgAy: " kg/mês",
      haftada: function (h, g, a) { return h + " vezes por semana" + (g ? " (" + g + " por dia)" : "") + " (" + a + " sessões/mês)"; },
      riskEvet: "Sim (com margem de risco ilustrativa)", riskHayir: "Não (só carvão, fogareiro e tabaco)",
      waEv: function (p, h, y) { return "Olá NARION, no cálculo ilustrativo para uso em casa (" + p + "), com " + h + " sessões por semana, a diferença anual ficou em ~" + y + ". Gostaria de informações sobre o lançamento do Smart HMD."; },
      waIs: function (p, g, m, c, n) { return "Olá NARION, quero deixar um pré-pedido de frota Smart HMD (" + p + ", " + g + " sessões/dia, ~" + m + " mesas, frota ilustrativa ~" + c + ", diferença líquida ilustrativa +" + n + "/mês)."; } }
  };
  var T = METIN[DIL];
  try { var kayit = localStorage.getItem("narion-pazar"); if (kayit && PAZAR[kayit]) secili = kayit; } catch (e) {}

  function $(id) { return document.getElementById(id); }
  function yaz(id, t) { var n = $(id); if (n) n.textContent = t; }

  function sabitleriYaz() {
    var v = degerler(secili);
    var alanlar = document.querySelectorAll("[data-m]");
    for (var i = 0; i < alanlar.length; i++) {
      var k = alanlar[i].getAttribute("data-m");
      if (v[k] != null) alanlar[i].textContent = v[k];
    }
    var dugmeler = document.querySelectorAll("[data-pazar]");
    for (var j = 0; j < dugmeler.length; j++) {
      dugmeler[j].setAttribute("aria-pressed", dugmeler[j].getAttribute("data-pazar") === secili ? "true" : "false");
    }
    var s = $("hmdTobaccoSlider"), p = PAZAR[secili];
    if (s) { s.min = p.tutMin; s.max = p.tutMax; s.step = p.tutAdim; s.value = p.tutIs; }
  }

  function wa(id, mesaj) {
    var b = $(id); if (b) b.href = "https://wa.me/905467331184?text=" + encodeURIComponent(mesaj);
  }

  root.calcHomeRoi = function () {
    var w = $("homeWeeklySlider"), d = $("homeDamageSlider");
    if (!w || !d) return;
    var p = PAZAR[secili];
    var haftalik = parseInt(w.value, 10) || 7, riskli = parseInt(d.value, 10) === 1;
    var aylik = Math.round(haftalik * 4.33), yillik = haftalik * 52;
    var e = ev(p, aylik, riskli);
    var gun = haftalik % 7 === 0 ? haftalik / 7 : 0;
    yaz("homeWeeklyLbl", T.haftada(haftalik, gun, aylik));
    yaz("homeDamageLbl", riskli ? T.riskEvet : T.riskHayir);
    yaz("homeDirectSave", para(p, e.dogrudan) + T.ay);
    yaz("homeExtraSave", para(p, e.risk) + T.ay);
    yaz("homeTimeSave", sayi(Math.round(yillik * 30 / 60)) + T.saatYil);
    yaz("homeCoalKg", sayi(Math.max(1, Math.round(yillik * F.evKup * F.kupKg))) + T.kgKoz +
      sayi(yillik * 9 / 1000, 1) + T.kgTutYil);
    yaz("homeMonthlyNet", para(p, e.net) + T.ay);
    yaz("homeYearlyNet", para(p, e.net * 12) + T.yil);
    wa("homeWaBtn", T.waEv(pazarAdi(p) + ", " + p.kod, haftalik, para(p, e.net * 12)));
  };

  root.calcHmdRoi = function () {
    var g = $("hmdDailySlider"), t = $("hmdTobaccoSlider"), s = $("hmdStaffSlider");
    if (!g || !s) return;
    var p = PAZAR[secili];
    var gunluk = parseInt(g.value, 10) || 100;
    var tutKg = t ? (parseFloat(t.value) || p.tutIs) : p.tutIs;
    var personel = parseInt(s.value, 10) || 0;
    var L = lounge(p, gunluk, tutKg, personel);
    yaz("hmdDailyLbl", gunluk + T.seansGun);
    yaz("hmdTobaccoLbl", para(p, tutKg) + "/kg (+" + para(p, L.tutFark) + T.ayK + ")");
    yaz("hmdStaffLbl", personel + T.personel + para(p, L.isFark) + ")");
    yaz("hmdMatSave", "+" + para(p, L.enerjiFark) + T.ay);
    yaz("hmdTobSave", "+" + para(p, L.tutFark) + T.ay + " (" + sayi(L.tutKgFarkAy, 1) + T.kgAy + ")");
    yaz("hmdStaffSave", "+" + para(p, L.isFark) + T.ay);
    yaz("hmdWearReserve", "−" + para(p, L.pilYip) + T.ay);
    yaz("hmdCapexPayback", "~" + para(p, L.capex) + " (" + L.masa + T.masa +
      (L.geriDonus ? sayi(L.geriDonus, 1) : "—") + T.ayKisa);
    yaz("hmdPayback", sayi(L.kozKgAy * 12 / 1000, 1) + T.tonKoz + sayi(Math.round(L.tutKgFarkAy * 12)) + T.kgTutYil);
    yaz("hmdMonthlyNet", para(p, L.net));
    yaz("hmdYearlyNet", para(p, L.net * 12));
    wa("hmdWaBtn", T.waIs(pazarAdi(p), gunluk, L.masa, para(p, L.capex), para(p, L.net)));
  };

  root.NarionMaliyet.secili = function () { return secili; };

  function hepsi() {
    sabitleriYaz(); root.calcHomeRoi(); root.calcHmdRoi();
    try { document.dispatchEvent(new CustomEvent("narion-pazar", { detail: secili })); } catch (e) {}
  }

  function baslat() {
    var dugmeler = document.querySelectorAll("[data-pazar]");
    for (var i = 0; i < dugmeler.length; i++) {
      dugmeler[i].addEventListener("click", function () {
        secili = this.getAttribute("data-pazar");
        try { localStorage.setItem("narion-pazar", secili); } catch (e) {}
        hepsi();
      });
    }
    hepsi();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", baslat);
  else baslat();
})(typeof window !== "undefined" ? window : this);
