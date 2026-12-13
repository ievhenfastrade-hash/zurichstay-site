# Builds the St. Moritz event page in en/de/ru from the English page shell.
import re, html, urllib.parse, json, os
ROOT=os.path.join(os.path.dirname(__file__),'..','public')
SLUG=dict(en='en/st-moritz-january-2027',de='de/st-moritz-januar-2027',ru='ru/sankt-morits-yanvar-2027')
px=lambda i,w,h=None:f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&amp;cs=tinysrgb&amp;w={w}"+(f"&amp;h={h}&amp;fit=crop" if h else "")
T=dict(
en=dict(title="St. Moritz in January 2027: Apartments near Snow Polo and The I.C.E. | ZurichStay",
 desc="Coming to St. Moritz for the Snow Polo World Cup (22–24 January 2027) or The I.C.E. (29–30 January)? We look for apartments and guest houses in St. Moritz and nearby Engadin villages at a sensible price.",
 eyebrow="St. Moritz · January 2027", h1="St. Moritz in January, without the five-star bill",
 lead="Snow Polo World Cup, 22–24 January. The I.C.E., 29–30 January. We look for apartments and guest houses in St. Moritz and the neighbouring Engadin villages, so you spend the day on the frozen lake and the night at a sensible price.",
 cta="Ask for options", wa="St. Moritz January 2027: dates, guests, budget per night",
 ev_eye="On the frozen lake", ev_h="Three weekends the whole Engadin turns up for",
 e1d="22–24 January 2027", e1="High-goal polo played on the snow of Lake St. Moritz, with the polo village around the field.",
 e2d="29–30 January 2027", e2="Rare and historic cars driven and judged on the ice of the same lake.",
 e3d="7, 14 and 21 February 2027", e3="Horse racing on the lake on three Sundays in a row.",
 ev_note="Dates as published by the organisers and the resort. ZurichStay is not affiliated with the events; tickets are sold by the organisers.",
 g_eye="The season", g_h="Polo on the snow, cars on the ice, furs on the promenade", g_sub="You come for the show. You do not have to pay hotel prices to see it.",
 credit="Mood images from Pexels and Unsplash. They do not show the apartments we offer.",
 w_h="What we look for on your behalf",
 w=["Apartments, guest houses and B&amp;Bs, not only hotels","St. Moritz itself and the villages on the Engadin rail and bus lines: Celerina, Samedan, Pontresina, Silvaplana, Zuoz","Short stays around the event weekends, where hosts accept them","A contact in English, German, Ukrainian or Russian"],
 w_p="Tell us your dates, the number of guests and your budget per night. We ask hosts in the valley and come back with what is really free, with the price and the way to the lake for each option. The search costs you nothing.",
 p_h="What to expect", p1="Our target per night", p2="Search fee for guests", p2v="none",
 p_note="A target, not a quoted price. Late January is peak season in the Engadin, and many apartments are let by the week. We confirm price and availability for your dates before you commit to anything.",
 f_h="Frequently asked questions",
 faq=[("Is there still anything free for the event weekends?","We cannot promise it. These are the busiest weeks of the winter. We ask hosts directly and tell you plainly what we find, including when the honest answer is a village a few stops away or a price above your budget."),
  ("Can I book only two or three nights?","Some hosts accept short stays, many let from Saturday to Saturday. We check the minimum stay for every option before we send it to you."),
  ("How do I get there from Zurich?","By train via Chur in about three and a half hours, or by car. If you fly in to Zurich, ask us about a transfer or a rental car."),
  ("Who is my contract with?","With the host or operator of the accommodation. ZurichStay arranges the stay and is not the landlord.")],
 alts=["St. Moritz at night with the lights reflected on the lake","Snow polo match in St. Moritz","Woman in a fur coat and beret in a snowy forest","Black Rolls-Royce parked on a street","Man in a fur coat in a snowy landscape","Person in a white fur coat in a snowy forest","Green sports car parked on a snowy road","SUV in a winter landscape in the Swiss Alps","Red train running through a snow-covered mountainside"]),
de=dict(title="St. Moritz im Januar 2027: Apartments zu Snow Polo und The I.C.E. | ZurichStay",
 desc="Sie kommen zum Snow Polo World Cup (22.–24. Januar 2027) oder zu The I.C.E. (29.–30. Januar) nach St. Moritz? Wir suchen Apartments und Gästehäuser in St. Moritz und den Nachbardörfern im Engadin zu einem vernünftigen Preis.",
 eyebrow="St. Moritz · Januar 2027", h1="St. Moritz im Januar, ohne Fünf-Sterne-Rechnung",
 lead="Snow Polo World Cup, 22.–24. Januar. The I.C.E., 29.–30. Januar. Wir suchen Apartments und Gästehäuser in St. Moritz und den Nachbardörfern im Engadin. So verbringen Sie den Tag auf dem gefrorenen See und die Nacht zu einem vernünftigen Preis.",
 cta="Optionen anfragen", wa="St. Moritz Januar 2027: Daten, Anzahl Gäste, Budget pro Nacht",
 ev_eye="Auf dem gefrorenen See", ev_h="Drei Wochenenden, zu denen das ganze Engadin kommt",
 e1d="22.–24. Januar 2027", e1="High-Goal-Polo auf dem Schnee des St. Moritzersees, mit dem Polo Village rund um das Spielfeld.",
 e2d="29.–30. Januar 2027", e2="Seltene und historische Automobile, gefahren und prämiert auf dem Eis desselben Sees.",
 e3d="7., 14. und 21. Februar 2027", e3="Pferderennen auf dem See an drei Sonntagen in Folge.",
 ev_note="Daten gemäss Veranstaltern und Destination. ZurichStay ist nicht mit den Anlässen verbunden; Tickets verkaufen die Veranstalter.",
 g_eye="Die Saison", g_h="Polo im Schnee, Autos auf dem Eis, Pelze auf der Promenade", g_sub="Sie kommen wegen der Show. Dafür müssen Sie keine Hotelpreise zahlen.",
 credit="Stimmungsbilder von Pexels und Unsplash. Sie zeigen nicht die Apartments, die wir vermitteln.",
 w_h="Was wir für Sie suchen",
 w=["Apartments, Gästehäuser und B&amp;Bs, nicht nur Hotels","St. Moritz selbst und die Dörfer an den Bahn- und Buslinien im Engadin: Celerina, Samedan, Pontresina, Silvaplana, Zuoz","Kurze Aufenthalte rund um die Event-Wochenenden, wo Gastgeber sie annehmen","Eine Ansprechperson auf Deutsch, Englisch, Ukrainisch oder Russisch"],
 w_p="Nennen Sie uns Ihre Daten, die Anzahl Gäste und Ihr Budget pro Nacht. Wir fragen Gastgeber im Tal an und melden uns mit dem, was wirklich frei ist, mit Preis und Weg zum See für jede Option. Die Suche kostet Sie nichts.",
 p_h="Womit Sie rechnen können", p1="Unser Ziel pro Nacht", p2="Suchgebühr für Gäste", p2v="keine",
 p_note="Ein Ziel, kein offerierter Preis. Ende Januar ist im Engadin Hochsaison, und viele Apartments werden wochenweise vermietet. Preis und Verfügbarkeit für Ihre Daten bestätigen wir, bevor Sie sich festlegen.",
 f_h="Häufige Fragen",
 faq=[("Ist an den Event-Wochenenden noch etwas frei?","Versprechen können wir es nicht. Es sind die gefragtesten Wochen des Winters. Wir fragen die Gastgeber direkt an und sagen Ihnen offen, was wir finden, auch wenn die ehrliche Antwort ein Dorf ein paar Haltestellen weiter oder ein Preis über Ihrem Budget ist."),
  ("Kann ich nur zwei oder drei Nächte buchen?","Manche Gastgeber nehmen Kurzaufenthalte an, viele vermieten von Samstag zu Samstag. Wir klären die Mindestdauer für jede Option, bevor wir sie Ihnen schicken."),
  ("Wie komme ich von Zürich nach St. Moritz?","Mit dem Zug über Chur in rund dreieinhalb Stunden oder mit dem Auto. Wenn Sie in Zürich landen, fragen Sie uns nach einem Transfer oder Mietwagen."),
  ("Mit wem schliesse ich den Vertrag?","Mit dem Gastgeber oder Betreiber der Unterkunft. ZurichStay vermittelt den Aufenthalt und ist nicht Vermieterin.")],
 alts=["St. Moritz bei Nacht, die Lichter spiegeln sich im See","Snow-Polo-Spiel in St. Moritz","Frau in Pelzmantel und Béret im verschneiten Wald","Schwarzer Rolls-Royce an einer Strasse","Mann im Pelzmantel in einer Schneelandschaft","Person im weissen Pelzmantel im verschneiten Wald","Grüner Sportwagen auf einer verschneiten Strasse","SUV in einer Winterlandschaft in den Schweizer Alpen","Roter Zug an einem verschneiten Berghang"]),
ru=dict(title="Санкт-Мориц в январе 2027: апартаменты к Snow Polo и The I.C.E. | ZurichStay",
 desc="Едете в Санкт-Мориц на Snow Polo World Cup (22–24 января 2027) или The I.C.E. (29–30 января)? Ищем апартаменты и гостевые дома в Санкт-Морице и соседних посёлках Энгадина по разумной цене.",
 eyebrow="Санкт-Мориц · январь 2027", h1="Санкт-Мориц в январе без счёта за пять звёзд",
 lead="Snow Polo World Cup, 22–24 января. The I.C.E., 29–30 января. Мы ищем апартаменты и гостевые дома в Санкт-Морице и соседних посёлках Энгадина. День вы проводите на замёрзшем озере, а ночуете по разумной цене.",
 cta="Запросить варианты", wa="Санкт-Мориц, январь 2027: даты, число гостей, бюджет за ночь",
 ev_eye="На замёрзшем озере", ev_h="Три уикенда, на которые съезжается весь Энгадин",
 e1d="22–24 января 2027", e1="Поло высшего класса на снегу озера Санкт-Мориц, вокруг поля работает поло-городок.",
 e2d="29–30 января 2027", e2="Редкие и исторические автомобили выезжают на лёд того же озера, жюри выбирает лучшие.",
 e3d="7, 14 и 21 февраля 2027", e3="Скачки на озере три воскресенья подряд.",
 ev_note="Даты указаны по данным организаторов и курорта. ZurichStay не связан с этими событиями; билеты продают организаторы.",
 g_eye="Сезон", g_h="Поло на снегу, автомобили на льду, меха на променаде", g_sub="Вы едете ради зрелища. Платить за него гостиничные цены не обязательно.",
 credit="Атмосферные фото с Pexels и Unsplash. На них не те апартаменты, которые мы предлагаем.",
 w_h="Что мы ищем для вас",
 w=["Апартаменты, гостевые дома и B&amp;B, а не только отели","Сам Санкт-Мориц и посёлки на железнодорожных и автобусных линиях Энгадина: Celerina, Samedan, Pontresina, Silvaplana, Zuoz","Короткие заезды на уикенды событий, там где хозяева на них согласны","Контакт на русском, украинском, английском или немецком"],
 w_p="Напишите даты, число гостей и бюджет за ночь. Мы опросим хозяев в долине и вернёмся с тем, что действительно свободно: с ценой и дорогой до озера по каждому варианту. Поиск для вас бесплатный.",
 p_h="На что рассчитывать", p1="Наша цель за ночь", p2="Плата за поиск для гостей", p2v="нет",
 p_note="Это цель, а не подтверждённая цена. Конец января в Энгадине считается пиком сезона, и многие апартаменты сдаются только неделями. Цену и наличие под ваши даты мы подтверждаем до того, как вы что-либо оплачиваете.",
 f_h="Частые вопросы",
 faq=[("Осталось ли что-то свободное на уикенды событий?","Обещать не можем. Это самые загруженные недели зимы. Мы спрашиваем хозяев напрямую и честно говорим, что нашли, даже если ответ такой: посёлок в нескольких остановках или цена выше вашего бюджета."),
  ("Можно ли забронировать всего две-три ночи?","Часть хозяев принимает короткие заезды, многие сдают с субботы по субботу. Минимальный срок мы уточняем по каждому варианту до того, как отправить его вам."),
  ("Как добраться из Цюриха?","Поездом через Кур примерно за три с половиной часа или на машине. Если прилетаете в Цюрих, спросите нас о трансфере или аренде автомобиля."),
  ("С кем я заключаю договор?","С хозяином или оператором жилья. ZurichStay подбирает размещение и не является арендодателем.")],
 alts=["Ночной Санкт-Мориц, огни отражаются в озере","Матч по поло на снегу в Санкт-Морице","Женщина в шубе и берете в заснеженном лесу","Чёрный Rolls-Royce на улице","Мужчина в шубе на фоне заснеженных гор","Белая шуба в заснеженном лесу","Зелёный спорткар на заснеженной дороге","Внедорожник зимой в Швейцарских Альпах","Красный поезд на заснеженном склоне"]),
)
EV=["Snow Polo World Cup","The I.C.E. St. Moritz","White Turf"]
ck='<svg class="ico" aria-hidden="true"><use href="#i-check"/></svg>'
def main_html(l):
    t=T[l]; a=t['alts']; wa="https://wa.me/41798850239?text="+urllib.parse.quote(t['wa'])
    fig=lambda cls,src,alt:f'        <figure{cls}><img loading="lazy" src="{src}" alt="{alt}"></figure>\n'
    mos=(fig(' class="w2 h2"',px(30401990,1300),a[1])+fig(' class="h2"',px(34189323,700,1000),a[2])+fig('',px(9294866,700,520),a[3])+fig('',px(10957659,700,520),a[4])
        +fig('','https://images.unsplash.com/photo-1611747582190-feff22542ba1?auto=format&amp;fit=crop&amp;w=700&amp;h=520&amp;q=72',a[5])+fig(' class="w2"','https://images.unsplash.com/photo-1769540070618-f71f70fc2e97?auto=format&amp;fit=crop&amp;w=1200&amp;h=520&amp;q=72',a[6])+fig('',px(18127728,700,520),a[7]))
    ev=''.join(f'        <li class="reveal"><span class="path-when">{t[f"e{i}d"]}</span><h3>{EV[i-1]}</h3><p>{t[f"e{i}"]}</p></li>\n' for i in (1,2,3))
    facts=''.join(f'          <li>{ck}<span>{x}</span></li>\n' for x in t['w'])
    faq=''.join(f'        <details><summary>{q}</summary><p>{an}</p></details>\n' for q,an in t['faq'])
    return f'''<main id="top">
  <section class="hero sub sm-hero">
    <img class="hero-img" src="{px(35334514,2000)}" alt="{a[0]}" fetchpriority="high" decoding="async">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow">{t['eyebrow']}</p>
        <h1>{t['h1']}</h1>
        <p class="lead">{t['lead']}</p>
        <p class="cta"><a class="btn btn-primary" href="{wa}" target="_blank" rel="noopener">{t['cta']}</a> <a class="btn btn-ghost sm-ghost" href="mailto:info@zurichstay.ch?subject=St.%20Moritz%202027">info@zurichstay.ch</a></p>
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
          <p class="price-row"><span>{t['p1']}</span><strong>CHF 150–200</strong></p>
          <p class="price-row"><span>{t['p2']}</span><strong>{t['p2v']}</strong></p>
          <p class="note">{t['p_note']}</p>
        </div>
        <figure class="sm-side"><img loading="lazy" src="https://images.unsplash.com/photo-1700251027137-7b3de1510c96?auto=format&amp;fit=crop&amp;w=900&amp;h=520&amp;q=72" alt="{a[8]}"></figure>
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
for l in SLUG:
    t=T[l]; p=shell; U='https://zurichstay.ch/'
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
    p=p.replace('?lang=en',f'?lang={l}')
    nav='<nav class="lang" aria-label="Language">\n        '+''.join(f'<button type="button" data-lang="{x}" data-href="/{SLUG[x]}">{x.upper()}</button>' for x in ('de','en','ru'))+'\n      </nav>'
    p=re.sub(r'<nav class="lang".*?</nav>','',p,flags=re.S)
    p=p.replace('<div class="top-actions">','<div class="top-actions">\n      '+nav,1)
    open(os.path.join(ROOT,SLUG[l]+'.html'),'w',encoding='utf-8').write(p)
    print(l,len(p))
