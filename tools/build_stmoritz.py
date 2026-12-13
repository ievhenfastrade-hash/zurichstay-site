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
 p_h="What to expect", p1="Our target per night", p1v="CHF 150–200", p2="Search fee for guests", p2v="none",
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
 p_h="Womit Sie rechnen können", p1="Unser Ziel pro Nacht", p1v="CHF 150–200", p2="Suchgebühr für Gäste", p2v="keine",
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
 p_h="На что рассчитывать", p1="Наша цель за ночь", p1v="CHF 150–200", p2="Плата за поиск для гостей", p2v="нет",
 p_note="Это цель, а не подтверждённая цена. Конец января в Энгадине считается пиком сезона, и многие апартаменты сдаются только неделями. Цену и наличие под ваши даты мы подтверждаем до того, как вы что-либо оплачиваете.",
 f_h="Частые вопросы",
 faq=[("Осталось ли что-то свободное на уикенды событий?","Обещать не можем. Это самые загруженные недели зимы. Мы спрашиваем хозяев напрямую и честно говорим, что нашли, даже если ответ такой: посёлок в нескольких остановках или цена выше вашего бюджета."),
  ("Можно ли забронировать всего две-три ночи?","Часть хозяев принимает короткие заезды, многие сдают с субботы по субботу. Минимальный срок мы уточняем по каждому варианту до того, как отправить его вам."),
  ("Как добраться из Цюриха?","Поездом через Кур примерно за три с половиной часа или на машине. Если прилетаете в Цюрих, спросите нас о трансфере или аренде автомобиля."),
  ("С кем я заключаю договор?","С хозяином или оператором жилья. ZurichStay подбирает размещение и не является арендодателем.")],
 alts=["Ночной Санкт-Мориц, огни отражаются в озере","Матч по поло на снегу в Санкт-Морице","Женщина в шубе и берете в заснеженном лесу","Чёрный Rolls-Royce на улице","Мужчина в шубе на фоне заснеженных гор","Белая шуба в заснеженном лесу","Зелёный спорткар на заснеженной дороге","Внедорожник зимой в Швейцарских Альпах","Красный поезд на заснеженном склоне"]),
)
EV=["Snow Polo World Cup","The I.C.E. St. Moritz","White Turf"]
US="https://images.unsplash.com/photo-%s?auto=format&amp;fit=crop&amp;w=%d&amp;h=520&amp;q=72"
TRAIN=US%("1700251027137-7b3de1510c96",900)
TD=dict(
en=dict(title="Davos in January 2027: Apartments in Davos and Klosters | ZurichStay",
 desc="Looking for a place to stay in Davos or Klosters in winter 2027, including the week of the World Economic Forum (18–22 January)? We ask apartment hosts and guest houses for you and tell you plainly what is free.",
 eyebrow="Davos · Winter 2027", h1="Davos this winter: a bed within reach of the Promenade",
 lead="The World Economic Forum meets from 18 to 22 January 2027, and the ski season runs around it. We look for apartments and guest houses in Davos, Klosters and the villages along the railway, and tell you honestly what is still available.",
 cta="Ask for options", wa="Davos winter 2027: dates, guests, budget per night",
 ev_eye="When Davos is full", ev_h="One week the world watches, and a whole winter around it",
 e1d="18–22 January 2027", e1="The Annual Meeting at the Davos Congress Centre. The busiest and most expensive week of the year in town.",
 e2d="Winter 2026/27", e2="Skiing on both sides of the valley, with far more choice and calmer prices outside the forum week.",
 e3d="Down the valley", e3="On the same railway line as Davos. Quieter, and often the place where a bed can still be found.",
 ev_note="Forum dates as published by the World Economic Forum and Davos Klosters. ZurichStay is not affiliated with the World Economic Forum and does not arrange accreditation or access to the meeting.",
 g_eye="The valley", g_h="Europe's highest town, two ski mountains, one railway", g_sub="Whether you come for meetings or for the slopes, you need somewhere to sleep first.",
 credit="Mood images from Pexels and Unsplash. They do not show the apartments we offer.",
 w_h="What we look for on your behalf",
 w=["Apartments, guest houses and B&amp;Bs, not only hotels","Davos Platz and Dorf, Klosters and the villages along the Rhaetian Railway","Stays for the forum week and for the rest of the winter season","A contact in English, German, Ukrainian or Russian"],
 w_p="Tell us your dates, the number of guests and your budget per night. We ask hosts in the valley and come back with what is really free, with the price and the travel time to Davos for each option. The search costs you nothing.",
 p_h="What to expect", p1="Price per night", p1v="on request", p2="Search fee for guests", p2v="none",
 p_note="We do not publish a price yet, because we are still collecting offers from hosts. During the forum week prices are a multiple of the normal rate and most places are booked long in advance. We confirm price and availability for your dates before you commit to anything.",
 f_h="Frequently asked questions",
 faq=[("Can you still find something for the forum week?","We cannot promise it. Most accommodation for that week is booked months ahead. We ask hosts directly and tell you plainly what we find, including when the honest answer is Klosters, a village further down the line, or nothing at all."),
  ("Can you get me into the World Economic Forum?","No. We arrange accommodation only. Participation and badges are a matter between you and the organisers."),
  ("How do I get there from Zurich?","By train via Landquart in about two and a half hours, or by car. If you fly in to Zurich, ask us about a transfer or a rental car."),
  ("Who is my contract with?","With the host or operator of the accommodation. ZurichStay arranges the stay and is not the landlord.")],
 alts=["Davos in winter seen from above, with sunlit mountains","Ski slopes above Davos with the town in the valley","Hot-air balloon above snow-covered mountains","Skiers on a slope near Davos","Hotel among snowy forests near Davos","Lake Davos in winter","Private jet on a snowy runway with mountains behind","Snow-covered alpine landscape near Davos","Red train running through a snow-covered mountainside"]),
de=dict(title="Davos im Januar 2027: Apartments in Davos und Klosters | ZurichStay",
 desc="Sie suchen eine Unterkunft in Davos oder Klosters im Winter 2027, auch in der Woche des World Economic Forum (18.–22. Januar)? Wir fragen Apartment-Anbieter und Gästehäuser für Sie an und sagen Ihnen offen, was frei ist.",
 eyebrow="Davos · Winter 2027", h1="Davos in diesem Winter: ein Bett in Reichweite der Promenade",
 lead="Das World Economic Forum tagt vom 18. bis 22. Januar 2027, rundherum läuft die Skisaison. Wir suchen Apartments und Gästehäuser in Davos, Klosters und den Dörfern an der Bahnlinie und sagen Ihnen ehrlich, was noch verfügbar ist.",
 evn=["World Economic Forum","Skisaison","Klosters"],
 cta="Optionen anfragen", wa="Davos Winter 2027: Daten, Anzahl Gäste, Budget pro Nacht",
 ev_eye="Wenn Davos voll ist", ev_h="Eine Woche im Blick der Welt und ein ganzer Winter darum herum",
 e1d="18.–22. Januar 2027", e1="Das Jahrestreffen im Kongresszentrum Davos. Die gefragteste und teuerste Woche des Jahres im Ort.",
 e2d="Winter 2026/27", e2="Skifahren auf beiden Talseiten, mit deutlich mehr Auswahl und ruhigeren Preisen ausserhalb der Forumswoche.",
 e3d="Talabwärts", e3="An derselben Bahnlinie wie Davos. Ruhiger, und oft der Ort, an dem sich noch ein Bett findet.",
 ev_note="Forumsdaten gemäss World Economic Forum und Davos Klosters. ZurichStay ist nicht mit dem World Economic Forum verbunden und vermittelt weder Akkreditierung noch Zutritt zum Treffen.",
 g_eye="Das Tal", g_h="Europas höchstgelegene Stadt, zwei Skiberge, eine Bahnlinie", g_sub="Ob Sie für Meetings oder für die Piste kommen: Zuerst brauchen Sie einen Schlafplatz.",
 credit="Stimmungsbilder von Pexels und Unsplash. Sie zeigen nicht die Apartments, die wir vermitteln.",
 w_h="Was wir für Sie suchen",
 w=["Apartments, Gästehäuser und B&amp;Bs, nicht nur Hotels","Davos Platz und Dorf, Klosters und die Dörfer an der Rhätischen Bahn","Aufenthalte in der Forumswoche und in der übrigen Wintersaison","Eine Ansprechperson auf Deutsch, Englisch, Ukrainisch oder Russisch"],
 w_p="Nennen Sie uns Ihre Daten, die Anzahl Gäste und Ihr Budget pro Nacht. Wir fragen Gastgeber im Tal an und melden uns mit dem, was wirklich frei ist, mit Preis und Reisezeit nach Davos für jede Option. Die Suche kostet Sie nichts.",
 p_h="Womit Sie rechnen können", p1="Preis pro Nacht", p1v="auf Anfrage", p2="Suchgebühr für Gäste", p2v="keine",
 p_note="Wir nennen noch keinen Preis, weil wir die Angebote der Gastgeber erst einholen. In der Forumswoche liegen die Preise bei einem Mehrfachen des üblichen Tarifs, und das meiste ist lange im Voraus gebucht. Preis und Verfügbarkeit für Ihre Daten bestätigen wir, bevor Sie sich festlegen.",
 f_h="Häufige Fragen",
 faq=[("Finden Sie für die Forumswoche noch etwas?","Versprechen können wir es nicht. Die meisten Unterkünfte sind für diese Woche Monate im Voraus gebucht. Wir fragen die Gastgeber direkt an und sagen Ihnen offen, was wir finden, auch wenn die ehrliche Antwort Klosters, ein Dorf weiter unten im Tal oder gar nichts ist."),
  ("Können Sie mir Zutritt zum World Economic Forum verschaffen?","Nein. Wir vermitteln ausschliesslich Unterkünfte. Teilnahme und Badges klären Sie mit den Veranstaltern."),
  ("Wie komme ich von Zürich nach Davos?","Mit dem Zug über Landquart in rund zweieinhalb Stunden oder mit dem Auto. Wenn Sie in Zürich landen, fragen Sie uns nach einem Transfer oder Mietwagen."),
  ("Mit wem schliesse ich den Vertrag?","Mit dem Gastgeber oder Betreiber der Unterkunft. ZurichStay vermittelt den Aufenthalt und ist nicht Vermieterin.")],
 alts=["Davos im Winter von oben, die Berge in der Sonne","Skipisten über Davos, der Ort im Tal","Heissluftballon über verschneiten Bergen","Skifahrer auf einer Piste bei Davos","Hotel zwischen verschneiten Wäldern bei Davos","Davosersee im Winter","Privatjet auf verschneiter Piste vor Bergen","Verschneite Alpenlandschaft bei Davos","Roter Zug an einem verschneiten Berghang"]),
ru=dict(title="Давос в январе 2027: апартаменты в Давосе и Клостерсе | ZurichStay",
 desc="Ищете жильё в Давосе или Клостерсе зимой 2027, в том числе на неделю Всемирного экономического форума (18–22 января)? Мы опросим хозяев апартаментов и гостевых домов и честно скажем, что свободно.",
 eyebrow="Давос · зима 2027", h1="Давос этой зимой: ночлег рядом с Променадом",
 lead="Всемирный экономический форум проходит 18–22 января 2027, вокруг него идёт лыжный сезон. Мы ищем апартаменты и гостевые дома в Давосе, Клостерсе и посёлках вдоль железной дороги и честно говорим, что ещё доступно.",
 evn=["Всемирный экономический форум","Лыжный сезон","Клостерс"],
 cta="Запросить варианты", wa="Давос, зима 2027: даты, число гостей, бюджет за ночь",
 ev_eye="Когда Давос переполнен", ev_h="Одна неделя на виду у всего мира и целая зима вокруг",
 e1d="18–22 января 2027", e1="Ежегодная встреча в Конгресс-центре Давоса. Самая загруженная и самая дорогая неделя года в городе.",
 e2d="Зима 2026/27", e2="Катание по обе стороны долины. Вне недели форума выбор намного шире, а цены спокойнее.",
 e3d="Ниже по долине", e3="На той же железнодорожной линии, что и Давос. Тише, и часто именно здесь ещё находится свободное жильё.",
 ev_note="Даты форума указаны по данным Всемирного экономического форума и Davos Klosters. ZurichStay не связан с форумом и не помогает с аккредитацией или доступом на встречу.",
 g_eye="Долина", g_h="Самый высокогорный город Европы, две лыжные горы, одна железная дорога", g_sub="Едете вы на встречи или на склоны, сначала нужно место для ночлега.",
 credit="Атмосферные фото с Pexels и Unsplash. На них не те апартаменты, которые мы предлагаем.",
 w_h="Что мы ищем для вас",
 w=["Апартаменты, гостевые дома и B&amp;B, а не только отели","Davos Platz и Dorf, Клостерс и посёлки вдоль Ретийской железной дороги","Проживание на неделю форума и на остальной зимний сезон","Контакт на русском, украинском, английском или немецком"],
 w_p="Напишите даты, число гостей и бюджет за ночь. Мы опросим хозяев в долине и вернёмся с тем, что действительно свободно: с ценой и временем в пути до Давоса по каждому варианту. Поиск для вас бесплатный.",
 p_h="На что рассчитывать", p1="Цена за ночь", p1v="по запросу", p2="Плата за поиск для гостей", p2v="нет",
 p_note="Цену мы пока не называем: предложения от хозяев ещё собираем. В неделю форума цены в несколько раз выше обычных, и почти всё забронировано задолго. Цену и наличие под ваши даты мы подтверждаем до того, как вы что-либо оплачиваете.",
 f_h="Частые вопросы",
 faq=[("Можно ли ещё найти жильё на неделю форума?","Обещать не можем. Большую часть жилья на эту неделю бронируют за месяцы. Мы спрашиваем хозяев напрямую и честно говорим, что нашли, даже если ответ такой: Клостерс, посёлок ниже по долине или ничего."),
  ("Поможете попасть на Всемирный экономический форум?","Нет. Мы занимаемся только жильём. Участие и бейджи вы решаете с организаторами."),
  ("Как добраться из Цюриха?","Поездом через Ландкварт примерно за два с половиной часа или на машине. Если прилетаете в Цюрих, спросите нас о трансфере или аренде автомобиля."),
  ("С кем я заключаю договор?","С хозяином или оператором жилья. ZurichStay подбирает размещение и не является арендодателем.")],
 alts=["Зимний Давос с высоты, горы в солнце","Лыжные склоны над Давосом, город в долине","Воздушный шар над заснеженными горами","Лыжники на склоне у Давоса","Отель среди заснеженного леса у Давоса","Давосское озеро зимой","Частный самолёт на заснеженной полосе на фоне гор","Заснеженный альпийский пейзаж у Давоса","Красный поезд на заснеженном склоне"]),
)
PAGES=[
 dict(page='lp-stmoritz',slug=SLUG,T=T,ev=EV,hero=35334514,subj='St.%20Moritz%202027',side=TRAIN,
  mosaic=[(' class="w2 h2"',(30401990,1300),1),(' class="h2"',(34189323,700,1000),2),('',(9294866,700,520),3),('',(10957659,700,520),4),('',US%("1611747582190-feff22542ba1",700),5),(' class="w2"',US%("1769540070618-f71f70fc2e97",1200),6),('',(18127728,700,520),7)]),
 dict(page='lp-davos',slug=dict(en='en/davos-january-2027',de='de/davos-januar-2027',ru='ru/davos-yanvar-2027'),T=TD,ev=["World Economic Forum","Ski season","Klosters"],hero=30131130,subj='Davos%202027',side=TRAIN,
  mosaic=[(' class="w2 h2"',(11035053,1300),1),(' class="h2"',(27205006,700,1000),2),('',(11034997,700,520),3),('',(30131132,700,520),4),('',(36803747,700,520),5),(' class="w2"',US%("1770334618966-7cd65daa8b90",1200),6),('',(30131129,700,520),7)]),
]
ck='<svg class="ico" aria-hidden="true"><use href="#i-check"/></svg>'
def main_html(l):
    t=T[l]; a=t['alts']; EV=t.get('evn',P['ev']); wa="https://wa.me/41798850239?text="+urllib.parse.quote(t['wa'])
    fig=lambda cls,src,alt:f'        <figure{cls}><img loading="lazy" src="{src}" alt="{alt}"></figure>\n'
    mos=''.join(fig(c,(px(*src) if isinstance(src,tuple) else src),a[n]) for c,src,n in P['mosaic'])
    ev=''.join(f'        <li class="reveal"><span class="path-when">{t[f"e{i}d"]}</span><h3>{EV[i-1]}</h3><p>{t[f"e{i}"]}</p></li>\n' for i in range(1,len(EV)+1))
    facts=''.join(f'          <li>{ck}<span>{x}</span></li>\n' for x in t['w'])
    faq=''.join(f'        <details><summary>{q}</summary><p>{an}</p></details>\n' for q,an in t['faq'])
    return f'''<main id="top">
  <section class="hero sub sm-hero">
    <img class="hero-img" src="{px(P['hero'],2000)}" alt="{a[0]}" fetchpriority="high" decoding="async">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow">{t['eyebrow']}</p>
        <h1>{t['h1']}</h1>
        <p class="lead">{t['lead']}</p>
        <p class="cta"><a class="btn btn-primary" href="{wa}" target="_blank" rel="noopener">{t['cta']}</a> <a class="btn btn-ghost sm-ghost" href="mailto:info@zurichstay.ch?subject={P['subj']}">info@zurichstay.ch</a></p>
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
        <figure class="sm-side"><img loading="lazy" src="{P['side']}" alt="{a[8]}"></figure>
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
for P in PAGES:
    T=P['T']; SLUG=P['slug']
    for l in SLUG:
        t=T[l]; p=shell.replace('data-page="lp-stmoritz"','data-page="'+P['page']+'"'); U='https://zurichstay.ch/'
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
