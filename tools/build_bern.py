# Builds the Bern page (de/en/ru/uk) from the St. Moritz page shell.
# Facts policy: only general, checkable facts about Bern; about our partner only what is confirmed in writing
# (Los Lorentes, 15.12.2026: "yes you can send us the request") — no partner name, no partner photos.
import re, html, urllib.parse, os
ROOT=os.path.join(os.path.dirname(__file__),'..','public')
SLUG=dict(de='de/wohnen-auf-zeit-bern',en='en/serviced-apartments-bern',ru='ru/apartamenty-bern',uk='uk/apartamenty-bern')
US=lambda i,w,h=None:f"https://images.unsplash.com/photo-{i}?auto=format&amp;fit=crop&amp;w={w}"+(f"&amp;h={h}" if h else "")+"&amp;q=72"
HERO="1643049478439-6a8c196c7d50"
MOSAIC=[(' class="w2 h2"',US("1658738795717-3fd594f4e1a9",1300),1),(' class="h2"',US("1723417853096-f7b032deaeec",700,1000),2),('',US("1662119429110-e771f0f72364",700,520),3),('',US("1521066415397-46eef7ec423e",700,520),4),('',US("1720041827103-e30dda57eb64",700,520),5),(' class="w2"',US("1503000068717-8c4abf623d32",1200,520),6),('',US("1720041827045-18e886179a27",700,520),7)]
SIDE="/img/interior.webp"
T=dict(
de=dict(title="Wohnen auf Zeit in Bern: möblierte Apartments und Aparthotels | ZurichStay",
 desc="Sie brauchen in Bern eine möblierte Unterkunft für einige Wochen oder Monate? Wir fragen bei einem Aparthotel und weiteren Anbietern in Bern für Ihre Daten an und senden Ihnen Vorschläge mit Preis und Bedingungen.",
 eyebrow="Bern · Wohnen auf Zeit", h1="Bern auf Zeit: möbliert wohnen in der Bundesstadt",
 lead="Für ein Projekt, ein Praktikum, Termine bei Behörden oder den Start in einer neuen Stelle: Wir suchen Aparthotels und möblierte Apartments in Bern und melden uns mit dem, was für Ihre Daten frei ist.",
 cta="Optionen anfragen", wa="Bern: Daten, Anzahl Gäste, Budget, Arbeitsort",
 ev_eye="Bern in Kürze", ev_h="Bundesstadt, Altstadt und Aare",
 evn=["Bundesstadt","UNESCO-Welterbe","Verbindung nach Zürich"],
 e1d="Bundeshaus", e1="Hier tagen Parlament und Bundesrat. Rundherum arbeiten Bundesverwaltung, Verbände und Botschaften.",
 e2d="Seit 1983", e2="Die Altstadt mit ihren Lauben, Brunnen und dem Zytglogge gehört zum UNESCO-Welterbe.",
 e3d="Rund 1 Stunde", e3="Intercity-Züge verbinden Bern und Zürich HB mehrmals pro Stunde, dazu direkte Züge zum Flughafen Zürich.",
 ev_note="In Bern nimmt ein Aparthotel unsere Anfragen bereits entgegen. Weitere Anbieter fragen wir je nach Daten und Budget zusätzlich an.",
 g_eye="Die Stadt", g_h="Lauben, Brunnen und die Aare mitten in der Stadt", g_sub="Wer in Bern wohnt, ist zu Fuss in der Altstadt und mit dem Zug schnell in Zürich, Basel oder Lausanne.",
 credit="Stimmungsbilder von Unsplash. Sie zeigen nicht die Unterkünfte, die wir vermitteln.",
 w_h="Was wir für Sie suchen",
 w=["Aparthotels und möblierte Apartments, vom Studio bis zur Familienwohnung","Kürzere und längere Aufenthalte; die Mindestdauer nennen wir bei jedem Angebot","Auf Wunsch eine Unterkunft mit Wohnsitzanmeldung, wir klären das vorab mit dem Anbieter","Eine Ansprechperson auf Deutsch, Englisch, Ukrainisch oder Russisch"],
 w_p="Nennen Sie uns Ihre Daten, die Anzahl Gäste, Ihr Budget und wo in Bern Sie arbeiten oder studieren. Wir fragen an und senden Ihnen passende Vorschläge mit Preis und Bedingungen. Die Suche kostet Sie nichts.",
 p_h="Womit Sie rechnen können", p1="Preis", p1v="auf Anfrage", p2="Suchgebühr für Gäste", p2v="keine",
 p_note="Preise hängen von Objekt, Saison und Aufenthaltsdauer ab. Preis und Verfügbarkeit bestätigen wir für Ihre Daten, bevor Sie sich festlegen.",
 f_h="Häufige Fragen",
 faq=[("Mit wem schliesse ich den Vertrag?","Je nach Anbieter direkt mit dem Betreiber der Unterkunft oder über ZurichStay. Wir sagen es Ihnen bei jedem Angebot. ZurichStay ist nicht Vermieterin."),
  ("Kann ich mich an der Adresse anmelden?","Das hängt vom Objekt ab. Wenn Sie die Wohnsitzanmeldung brauchen, klären wir das mit dem Anbieter, bevor wir Ihnen ein Angebot senden."),
  ("Wie schnell erhalte ich Vorschläge?","Wir melden uns innert 24 Stunden mit einem ersten Stand, auch wenn noch nicht alle Anbieter geantwortet haben."),
  ("Wie komme ich von Zürich nach Bern?","Mit dem Intercity ab Zürich HB in rund einer Stunde, mehrmals pro Stunde. Vom Flughafen Zürich fahren ebenfalls direkte Züge nach Bern.")],
 alts=["Bern in der Abenddämmerung mit dem Münster und den Alpen","Altstadt von Bern an der Aare mit Brücke","Zytglogge in der Berner Altstadt am Abend","Bundeshaus in Bern bei Nacht","Dächer der Berner Altstadt","Berner Münster","Bern bei Nacht von oben","Brücke über die Aare in Bern im Herbst","Helles möbliertes Wohnzimmer mit Sofa und grossem Fenster"]),
en=dict(title="Serviced apartments in Bern for weeks or months | ZurichStay",
 desc="Need a furnished place in Bern for a few weeks or months? We ask an aparthotel and other providers in Bern for your dates and send you options with price and terms.",
 eyebrow="Bern · Temporary housing", h1="Bern for a while: furnished living in the federal city",
 lead="For a project, an internship, appointments with the authorities or a new job: we look for aparthotels and furnished apartments in Bern and come back with what is free for your dates.",
 cta="Ask for options", wa="Bern: dates, number of guests, budget, place of work",
 ev_eye="Bern at a glance", ev_h="Federal city, old town and the Aare",
 evn=["Federal city","UNESCO World Heritage","Link to Zurich"],
 e1d="Federal Palace", e1="Seat of the Swiss parliament and government, surrounded by the federal administration, associations and embassies.",
 e2d="Since 1983", e2="The old town with its arcades, fountains and the Zytglogge clock tower is a UNESCO World Heritage site.",
 e3d="About 1 hour", e3="Intercity trains run between Bern and Zurich main station several times an hour, with direct trains to Zurich Airport too.",
 ev_note="In Bern an aparthotel already accepts our requests. Depending on your dates and budget, we also ask other providers.",
 g_eye="The city", g_h="Arcades, fountains and the Aare in the middle of town", g_sub="Living in Bern, you walk to the old town and reach Zurich, Basel or Lausanne quickly by train.",
 credit="Mood images from Unsplash. They do not show the accommodation we offer.",
 w_h="What we look for on your behalf",
 w=["Aparthotels and furnished apartments, from studios to family flats","Shorter and longer stays; we state the minimum stay with every offer","If you need it, a place where you can register your residence; we check this with the provider first","A contact in English, German, Ukrainian or Russian"],
 w_p="Tell us your dates, the number of guests, your budget and where in Bern you will work or study. We ask providers and send you suitable options with price and terms. The search costs you nothing.",
 p_h="What to expect", p1="Price", p1v="on request", p2="Search fee for guests", p2v="none",
 p_note="Prices depend on the property, the season and the length of stay. We confirm price and availability for your dates before you commit to anything.",
 f_h="Frequently asked questions",
 faq=[("Who is my contract with?","Depending on the provider, directly with the operator of the accommodation or through ZurichStay. We tell you with every offer. ZurichStay is not the landlord."),
  ("Can I register my residence at the address?","That depends on the property. If you need to register, we check it with the provider before we send you an offer."),
  ("How soon will I get options?","We come back within 24 hours with a first update, even if not every provider has replied yet."),
  ("How do I get from Zurich to Bern?","By Intercity from Zurich main station in about an hour, several times an hour. There are also direct trains from Zurich Airport to Bern.")],
 alts=["Bern at dusk with the cathedral and the Alps","Bern old town on the Aare with a bridge","Zytglogge clock tower in Bern old town in the evening","Federal Palace in Bern at night","Rooftops of Bern old town","Bern Minster","Bern at night from above","Bridge over the Aare in Bern in autumn","Bright furnished living room with a sofa and a large window"]),
ru=dict(title="Временное жильё в Берне: меблированные апартаменты | ZurichStay",
 desc="Нужно меблированное жильё в Берне на несколько недель или месяцев? Мы запросим апарт-отель и других арендодателей в Берне под ваши даты и пришлём варианты с ценой и условиями.",
 eyebrow="Берн · Временное жильё", h1="Берн на время: меблированное жильё в федеральном городе",
 lead="Для проекта, стажировки, визитов в ведомства или новой работы: мы ищем апарт-отели и меблированные апартаменты в Берне и возвращаемся с тем, что свободно на ваши даты.",
 cta="Запросить варианты", wa="Берн: даты, число гостей, бюджет, место работы",
 ev_eye="Берн коротко", ev_h="Федеральный город, Старый город и Ааре",
 evn=["Федеральный город","Наследие ЮНЕСКО","Связь с Цюрихом"],
 e1d="Бундесхаус", e1="Здесь заседают парламент и правительство Швейцарии. Вокруг работают федеральные ведомства, ассоциации и посольства.",
 e2d="С 1983 года", e2="Старый город с аркадами, фонтанами и часовой башней Цитглогге входит в список Всемирного наследия ЮНЕСКО.",
 e3d="Около 1 часа", e3="Поезда Intercity ходят между Берном и главным вокзалом Цюриха несколько раз в час, есть прямые поезда в аэропорт Цюриха.",
 ev_note="В Берне апарт-отель уже принимает наши запросы. В зависимости от дат и бюджета мы дополнительно опрашиваем других арендодателей.",
 g_eye="Город", g_h="Аркады, фонтаны и Ааре в центре города", g_sub="Из Берна до Старого города можно дойти пешком, а до Цюриха, Базеля или Лозанны быстро доехать поездом.",
 credit="Атмосферные фото с Unsplash. На них не то жильё, которое мы предлагаем.",
 w_h="Что мы ищем для вас",
 w=["Апарт-отели и меблированные апартаменты, от студии до семейной квартиры","Короткое и долгое проживание; минимальный срок указываем в каждом предложении","По желанию жильё с возможностью регистрации (Anmeldung), уточняем заранее у арендодателя","Контакт на русском, украинском, английском или немецком"],
 w_p="Напишите даты, число гостей, бюджет и где в Берне вы будете работать или учиться. Мы сделаем запросы и пришлём подходящие варианты с ценой и условиями. Поиск для вас бесплатный.",
 p_h="На что рассчитывать", p1="Цена", p1v="по запросу", p2="Плата за поиск для гостей", p2v="нет",
 p_note="Цена зависит от объекта, сезона и срока проживания. Цену и наличие под ваши даты мы подтверждаем до того, как вы что-либо решите.",
 f_h="Частые вопросы",
 faq=[("С кем я заключаю договор?","В зависимости от арендодателя: напрямую с оператором жилья или через ZurichStay. Мы говорим это в каждом предложении. ZurichStay не является арендодателем."),
  ("Можно ли зарегистрироваться по адресу?","Зависит от объекта. Если вам нужна регистрация, мы уточняем это у арендодателя до того, как пришлём предложение."),
  ("Как быстро я получу варианты?","В течение 24 часов мы сообщим первые результаты, даже если ответили ещё не все арендодатели."),
  ("Как добраться из Цюриха в Берн?","Поездом Intercity от главного вокзала Цюриха примерно за час, несколько раз в час. Из аэропорта Цюриха тоже ходят прямые поезда в Берн.")],
 alts=["Берн в сумерках с собором и Альпами","Старый город Берна на Ааре с мостом","Часовая башня Цитглогге вечером","Бундесхаус в Берне ночью","Крыши Старого города Берна","Бернский собор","Ночной Берн с высоты","Мост через Ааре осенью","Светлая меблированная гостиная с диваном и большим окном"]),
uk=dict(title="Тимчасове житло в Берні: мебльовані апартаменти | ZurichStay",
 desc="Потрібне мебльоване житло в Берні на кілька тижнів чи місяців? Ми запитаємо апарт-готель та інших орендодавців у Берні під ваші дати й надішлемо варіанти з ціною та умовами.",
 eyebrow="Берн · Тимчасове житло", h1="Берн на певний час: мебльоване житло у федеральному місті",
 lead="Для проєкту, стажування, візитів до установ або нової роботи: ми шукаємо апарт-готелі та мебльовані апартаменти в Берні й повертаємося з тим, що вільне на ваші дати.",
 cta="Запитати варіанти", wa="Берн: дати, кількість гостей, бюджет, місце роботи",
 ev_eye="Берн коротко", ev_h="Федеральне місто, Старе місто та Ааре",
 evn=["Федеральне місто","Спадщина ЮНЕСКО","Зв'язок із Цюрихом"],
 e1d="Бундесгаус", e1="Тут засідають парламент і уряд Швейцарії. Довкола працюють федеральні відомства, асоціації та посольства.",
 e2d="З 1983 року", e2="Старе місто з аркадами, фонтанами й годинниковою вежею Цитглогге входить до Світової спадщини ЮНЕСКО.",
 e3d="Близько 1 години", e3="Потяги Intercity курсують між Берном і головним вокзалом Цюриха кілька разів на годину, є прямі потяги до аеропорту Цюриха.",
 ev_note="У Берні апарт-готель уже приймає наші запити. Залежно від дат і бюджету ми додатково запитуємо інших орендодавців.",
 g_eye="Місто", g_h="Аркади, фонтани й Ааре в центрі міста", g_sub="З Берна до Старого міста можна дійти пішки, а до Цюриха, Базеля чи Лозанни швидко доїхати потягом.",
 credit="Атмосферні фото з Unsplash. На них не те житло, яке ми пропонуємо.",
 w_h="Що ми шукаємо для вас",
 w=["Апарт-готелі та мебльовані апартаменти, від студії до сімейної квартири","Коротке й довге проживання; мінімальний термін вказуємо в кожній пропозиції","За бажанням житло з можливістю реєстрації (Anmeldung), уточнюємо заздалегідь в орендодавця","Контакт українською, російською, англійською або німецькою"],
 w_p="Напишіть дати, кількість гостей, бюджет і де в Берні ви працюватимете чи навчатиметеся. Ми зробимо запити й надішлемо відповідні варіанти з ціною та умовами. Пошук для вас безкоштовний.",
 p_h="На що розраховувати", p1="Ціна", p1v="за запитом", p2="Плата за пошук для гостей", p2v="немає",
 p_note="Ціна залежить від об'єкта, сезону та терміну проживання. Ціну й наявність на ваші дати ми підтверджуємо до того, як ви щось вирішите.",
 f_h="Часті запитання",
 faq=[("З ким я укладаю договір?","Залежно від орендодавця: безпосередньо з оператором житла або через ZurichStay. Ми повідомляємо це в кожній пропозиції. ZurichStay не є орендодавцем."),
  ("Чи можна зареєструватися за адресою?","Залежить від об'єкта. Якщо вам потрібна реєстрація, ми уточнюємо це в орендодавця до того, як надішлемо пропозицію."),
  ("Як швидко я отримаю варіанти?","Протягом 24 годин ми повідомимо перші результати, навіть якщо відповіли ще не всі орендодавці."),
  ("Як дістатися з Цюриха до Берна?","Потягом Intercity від головного вокзалу Цюриха приблизно за годину, кілька разів на годину. З аеропорту Цюриха теж курсують прямі потяги до Берна.")],
 alts=["Берн у сутінках із собором і Альпами","Старе місто Берна на Ааре з мостом","Годинникова вежа Цитглогге ввечері","Бундесгаус у Берні вночі","Дахи Старого міста Берна","Бернський собор","Нічний Берн з висоти","Міст через Ааре восени","Світла мебльована вітальня з диваном і великим вікном"]),
)
ck='<svg class="ico" aria-hidden="true"><use href="#i-check"/></svg>'
def main_html(l):
    t=T[l]; a=t['alts']; wa="https://wa.me/41798850239?text="+urllib.parse.quote(t['wa'])
    fig=lambda cls,src,alt:f'        <figure{cls}><img loading="lazy" src="{src}" alt="{alt}"></figure>\n'
    mos=''.join(fig(c,src,a[n]) for c,src,n in MOSAIC)
    ev=''.join(f'        <li class="reveal"><span class="path-when">{t[f"e{i}d"]}</span><h3>{t["evn"][i-1]}</h3><p>{t[f"e{i}"]}</p></li>\n' for i in range(1,4))
    facts=''.join(f'          <li>{ck}<span>{x}</span></li>\n' for x in t['w'])
    faq=''.join(f'        <details><summary>{q}</summary><p>{an}</p></details>\n' for q,an in t['faq'])
    return f'''<main id="top">
  <section class="hero sub sm-hero">
    <img class="hero-img" src="{US(HERO,2000)}" alt="{a[0]}" fetchpriority="high" decoding="async">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow">{t['eyebrow']}</p>
        <h1>{t['h1']}</h1>
        <p class="lead">{t['lead']}</p>
        <p class="cta"><a class="btn btn-primary" href="{wa}" target="_blank" rel="noopener">{t['cta']}</a> <a class="btn btn-ghost sm-ghost" href="mailto:info@zurichstay.ch?subject=Bern">info@zurichstay.ch</a></p>
      </div>
    </div>
  </section>

  <section class="section navy path-sec sm-events-sec">
    <div class="wrap">
      <div class="head center reveal"><p class="eyebrow">{t['ev_eye']}</p><h2>{t['ev_h']}</h2></div>
      <ol class="sm-events">
{ev}      </ol>
      <p class="path-note reveal">{t['ev_note']}</p>
    </div>
  </section>

  <section class="section sm-gallery-sec">
    <div class="wrap">
      <div class="head center reveal"><p class="eyebrow">{t['g_eye']}</p><h2>{t['g_h']}</h2><p class="sm-sub">{t['g_sub']}</p></div>
      <div class="sm-mosaic reveal">
{mos}      </div>
      <p class="sm-credit">{t['credit']}</p>
    </div>
  </section>

  <section class="section sand">
    <div class="wrap split">
      <div class="reveal">
        <h2>{t['w_h']}</h2>
        <ul class="facts">
{facts}        </ul>
        <p class="lp-body">{t['w_p']}</p>
      </div>
      <div class="reveal d1">
        <div class="price">
          <h3>{t['p_h']}</h3>
          <p class="price-row"><span>{t['p1']}</span><strong>{t['p1v']}</strong></p>
          <p class="price-row"><span>{t['p2']}</span><strong>{t['p2v']}</strong></p>
          <p class="note">{t['p_note']}</p>
        </div>
        <figure class="sm-side"><img loading="lazy" src="{SIDE}" alt="{a[8]}"></figure>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="head center reveal"><h2>{t['f_h']}</h2></div>
      <div class="faq reveal">
{faq}      </div>
      <p class="cta center lp-cta"><a class="btn btn-primary" href="{wa}" target="_blank" rel="noopener">{t['cta']}</a></p>
    </div>
  </section>
</main>'''
shell=open(os.path.join(ROOT,'en/st-moritz-january-2027.html'),encoding='utf-8').read()
U='https://zurichstay.ch/'
for l in SLUG:
    t=T[l]; p=shell.replace('data-page="lp-stmoritz"','data-page="lp-bern"')
    p=re.sub(r'<main id="top">.*?</main>',lambda m:main_html(l),p,flags=re.S)
    p=p.replace('<html lang="en" data-fixed-lang="en">',f'<html lang="{l}" data-fixed-lang="{l}">')
    p=re.sub(r'<title>.*?</title>',lambda m:f"<title>{t['title']}</title>",p)
    for k in ('name="description"','property="og:title"','property="og:description"'):
        v=t['title'] if 'title' in k else t['desc']
        p=re.sub(r'(<meta '+re.escape(k)+r' content=")[^"]*',lambda m:m.group(1)+html.escape(v),p)
    alt=''.join(f'<link rel="alternate" hreflang="{x}" href="{U}{SLUG[x]}">\n' for x in SLUG)+f'<link rel="alternate" hreflang="x-default" href="{U}{SLUG["en"]}">\n'
    p=re.sub(r'(<link rel="alternate" hreflang=[^\n]*\n)+',lambda m:alt,p,count=1)
    p=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{U}{SLUG[l]}">',p)
    p=re.sub(r'(<meta property="og:url" content=")[^"]*',lambda m:m.group(1)+U+SLUG[l],p)
    p=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m.group(1)+US(HERO,1200,630).replace('&amp;','&amp;'),p)
    p=p.replace('?lang=en',f'?lang={l}')
    nav='<nav class="lang" aria-label="Language">\n        '+''.join(f'<button type="button" data-lang="{x}" data-href="/{SLUG[x]}">{x.upper()}</button>' for x in ('de','en','uk','ru'))+'\n      </nav>'
    p=re.sub(r'<nav class="lang".*?</nav>','',p,flags=re.S)
    p=p.replace('<div class="top-actions">','<div class="top-actions">\n      '+nav,1)
    os.makedirs(os.path.dirname(os.path.join(ROOT,SLUG[l])),exist_ok=True)
    open(os.path.join(ROOT,SLUG[l]+'.html'),'w',encoding='utf-8').write(p)
    print(l,len(p))
