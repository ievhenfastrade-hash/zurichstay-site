# -*- coding: utf-8 -*-
"""Adds the 'current options' cards and the trust block to the home page (4 languages)."""
import json,re,os
PUB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public')
T={
'de':{'op.eyebrow':'Aktuelle Optionen','op.title':'Apartments mit offenem Preis','op.lead':'Eine Auswahl bei unseren Partnern. Verfügbarkeit prüfen wir für Ihre Daten persönlich.',
 'op.sym':'Symbolbild','op.reg':'Anmeldung','op.cta':'Für meine Daten anfragen',
 'op1.t':'Acasa Suites · Studio Suite','op1.a':'Zürich Oerlikon','op1.f1':'Hotel-Apartment mit Küchenzeile','op1.f2':'Gym und Spa inklusive','op1.f3':'Ab 7 Nächten','op1.p':"ab CHF 3'300 / Monat",'op1.r':'auf Anfrage',
 'op2.t':'Studio mit Balkon','op2.a':'Zürich Oerlikon','op2.f1':'Eigene Küche und eigenes Bad','op2.f2':'All-inclusive, Bettwäsche inbegriffen','op2.f3':'Ab 4 Wochen, Einzug donnerstags','op2.p':"CHF 520 / Woche (ca. CHF 2'250 / Monat)",'op2.r':'Aufenthaltsbestätigung für die Anmeldung',
 'op3.t':'Studio am Flughafen','op3.a':'Kloten','op3.f1':'Kitchenette und eigenes Bad','op3.f2':'Bus zum Flughafen vor der Tür','op3.f3':'Auch für 1–4 Wochen','op3.p':"ab ca. CHF 1'750 / Monat",'op3.r':'wird für Ihre Daten geklärt',
 'op4.t':'Studio mit Balkon für bis zu 3 Personen','op4.a':'Kloten','op4.f1':'Doppelbett und Schlafsofa, eigene Küche','op4.f2':'Waschmaschine und Tumbler im Haus','op4.f3':'Ideal für Projekte und Familienbesuch','op4.p':"ab ca. CHF 2'750 / Monat",'op4.r':'nicht möglich',
 'op5.t':'Acasa Suites · 2-Bedroom Suite','op5.a':'Zürich Oerlikon','op5.f1':'Zwei Schlafzimmer, bis 6 Personen','op5.f2':'Wohn-/Esszimmer und Küchenzeile','op5.f3':'Gym und Spa inklusive','op5.p':'Preis auf Anfrage','op5.r':'auf Anfrage',
 'tr.eyebrow':'Sicher buchen','tr.title':'So sind Sie geschützt','tr.c1t':'Nur professionelle Anbieter','tr.c1':'Wir vermitteln Apartments von Firmen mit Adresse, Rezeption oder Self-Check-in – keine Privatinserate.',
 'tr.c2t':'Keine Vorauszahlung für die Suche','tr.c2':'Die Suche ist kostenlos. Sie zahlen erst, wenn Sie die schriftliche Buchungsbestätigung des Anbieters haben.',
 'tr.c3t':'Klare Bedingungen vor der Buchung','tr.c3':'Endpreis, Kaution, Mindestdauer und ob die Anmeldung möglich ist: Sie wissen es, bevor Sie zusagen.',
 'tr.c4t':'Eine Person, die Sie erreichen','tr.c4':'Ievhen Bondarew begleitet Sie persönlich bis zum Einzug – per E-Mail, Telefon, WhatsApp oder Telegram.'},
'en':{'op.eyebrow':'Current options','op.title':'Apartments with open prices','op.lead':'A selection from our partners. We check availability for your dates personally.',
 'op.sym':'Sample image','op.reg':'Address registration','op.cta':'Ask for my dates',
 'op1.t':'Acasa Suites · Studio Suite','op1.a':'Zurich Oerlikon','op1.f1':'Hotel apartment with kitchenette','op1.f2':'Gym and spa included','op1.f3':'From 7 nights','op1.p':'from CHF 3,300 / month','op1.r':'on request',
 'op2.t':'Studio with balcony','op2.a':'Zurich Oerlikon','op2.f1':'Private kitchen and bathroom','op2.f2':'All-inclusive, bed linen included','op2.f3':'From 4 weeks, move-in on Thursdays','op2.p':'CHF 520 / week (approx. CHF 2,250 / month)','op2.r':'confirmation of stay for registration',
 'op3.t':'Studio near the airport','op3.a':'Kloten','op3.f1':'Kitchenette and private bathroom','op3.f2':'Bus to the airport at the door','op3.f3':'Also for 1–4 weeks','op3.p':'from approx. CHF 1,750 / month','op3.r':'checked for your dates',
 'op4.t':'Studio with balcony for up to 3 guests','op4.a':'Kloten','op4.f1':'Double bed and sofa bed, private kitchen','op4.f2':'Washer and dryer in the building','op4.f3':'Good for projects and family visits','op4.p':'from approx. CHF 2,750 / month','op4.r':'not possible',
 'op5.t':'Acasa Suites · 2-bedroom suite','op5.a':'Zurich Oerlikon','op5.f1':'Two bedrooms, up to 6 guests','op5.f2':'Living/dining room and kitchenette','op5.f3':'Gym and spa included','op5.p':'Price on request','op5.r':'on request',
 'tr.eyebrow':'Book safely','tr.title':'How you are protected','tr.c1t':'Professional operators only','tr.c1':'We arrange apartments from companies with an address, a reception or self check-in – no private listings.',
 'tr.c2t':'No advance payment for the search','tr.c2':'The search is free. You pay only once you have the operator’s written booking confirmation.',
 'tr.c3t':'Clear terms before you book','tr.c3':'Final price, deposit, minimum stay and whether address registration is possible: you know before you commit.',
 'tr.c4t':'One person you can reach','tr.c4':'Ievhen Bondarew supports you personally until move-in – by email, phone, WhatsApp or Telegram.'},
'uk':{'op.eyebrow':'Актуальні варіанти','op.title':'Апартаменти з відкритою ціною','op.lead':'Добірка в наших партнерів. Наявність на ваші дати ми перевіряємо особисто.',
 'op.sym':'Фото для прикладу','op.reg':'Реєстрація за адресою','op.cta':'Запитати на мої дати',
 'op1.t':'Acasa Suites · Studio Suite','op1.a':'Цюрих, Oerlikon','op1.f1':'Готельні апартаменти з міні-кухнею','op1.f2':'Спортзал і спа включено','op1.f3':'Від 7 ночей','op1.p':"від CHF 3'300 / місяць",'op1.r':'за запитом',
 'op2.t':'Студія з балконом','op2.a':'Цюрих, Oerlikon','op2.f1':'Власна кухня та ванна','op2.f2':'Усе включено, постіль також','op2.f3':'Від 4 тижнів, заселення по четвергах','op2.p':"CHF 520 / тиждень (прибл. CHF 2'250 / місяць)",'op2.r':'підтвердження проживання для реєстрації',
 'op3.t':'Студія біля аеропорту','op3.a':'Kloten','op3.f1':'Міні-кухня та власна ванна','op3.f2':'Автобус до аеропорту поруч','op3.f3':'Також на 1–4 тижні','op3.p':"від прибл. CHF 1'750 / місяць",'op3.r':'уточнюємо на ваші дати',
 'op4.t':'Студія з балконом до 3 осіб','op4.a':'Kloten','op4.f1':'Двоспальне ліжко і диван-ліжко, власна кухня','op4.f2':'Пральна і сушильна машини в будинку','op4.f3':'Для проєктів і приїзду родини','op4.p':"від прибл. CHF 2'750 / місяць",'op4.r':'неможлива',
 'op5.t':'Acasa Suites · сьют із 2 спальнями','op5.a':'Цюрих, Oerlikon','op5.f1':'Дві спальні, до 6 осіб','op5.f2':'Вітальня-їдальня та міні-кухня','op5.f3':'Спортзал і спа включено','op5.p':'Ціна за запитом','op5.r':'за запитом',
 'tr.eyebrow':'Безпечне бронювання','tr.title':'Як ви захищені','tr.c1t':'Лише професійні оператори','tr.c1':'Ми підбираємо апартаменти компаній з адресою, рецепцією або самостійним заселенням – без приватних оголошень.',
 'tr.c2t':'Без передоплати за пошук','tr.c2':'Пошук безкоштовний. Ви платите лише після письмового підтвердження бронювання від оператора.',
 'tr.c3t':'Чіткі умови до бронювання','tr.c3':'Остаточна ціна, застава, мінімальний строк і чи можлива реєстрація: ви знаєте це до згоди.',
 'tr.c4t':'Людина, з якою можна звʼязатися','tr.c4':'Ievhen Bondarew супроводжує вас особисто до заселення – поштою, телефоном, у WhatsApp або Telegram.'},
'ru':{'op.eyebrow':'Актуальные варианты','op.title':'Апартаменты с открытой ценой','op.lead':'Подборка у наших партнёров. Наличие на ваши даты мы проверяем лично.',
 'op.sym':'Фото для примера','op.reg':'Регистрация по адресу','op.cta':'Запросить на мои даты',
 'op1.t':'Acasa Suites · Studio Suite','op1.a':'Цюрих, Oerlikon','op1.f1':'Гостиничные апартаменты с мини-кухней','op1.f2':'Спортзал и спа включены','op1.f3':'От 7 ночей','op1.p':"от CHF 3'300 / месяц",'op1.r':'по запросу',
 'op2.t':'Студия с балконом','op2.a':'Цюрих, Oerlikon','op2.f1':'Своя кухня и ванная','op2.f2':'Всё включено, постельное бельё тоже','op2.f3':'От 4 недель, заезд по четвергам','op2.p':"CHF 520 / неделя (ок. CHF 2'250 / месяц)",'op2.r':'подтверждение проживания для регистрации',
 'op3.t':'Студия у аэропорта','op3.a':'Kloten','op3.f1':'Мини-кухня и своя ванная','op3.f2':'Автобус до аэропорта рядом','op3.f3':'Также на 1–4 недели','op3.p':"от ок. CHF 1'750 / месяц",'op3.r':'уточняем на ваши даты',
 'op4.t':'Студия с балконом до 3 человек','op4.a':'Kloten','op4.f1':'Двуспальная кровать и диван-кровать, своя кухня','op4.f2':'Стиральная и сушильная машины в доме','op4.f3':'Для проектов и приезда семьи','op4.p':"от ок. CHF 2'750 / месяц",'op4.r':'невозможна',
 'op5.t':'Acasa Suites · сьют с 2 спальнями','op5.a':'Цюрих, Oerlikon','op5.f1':'Две спальни, до 6 человек','op5.f2':'Гостиная-столовая и мини-кухня','op5.f3':'Спортзал и спа включены','op5.p':'Цена по запросу','op5.r':'по запросу',
 'tr.eyebrow':'Безопасное бронирование','tr.title':'Как вы защищены','tr.c1t':'Только профессиональные операторы','tr.c1':'Мы подбираем апартаменты компаний с адресом, ресепшеном или самостоятельным заселением – без частных объявлений.',
 'tr.c2t':'Без предоплаты за поиск','tr.c2':'Поиск бесплатный. Вы платите только после письменного подтверждения брони от оператора.',
 'tr.c3t':'Понятные условия до брони','tr.c3':'Итоговая цена, залог, минимальный срок и возможна ли регистрация: вы знаете это до согласия.',
 'tr.c4t':'Человек, с которым можно связаться','tr.c4':'Ievhen Bondarew сопровождает вас лично до заселения – по почте, телефону, в WhatsApp или Telegram.'}}
CARDS=[('op1','acasa-studio.webp',False,'Oerlikon','acasa-suites.html'),('op2','area-oerlikon.webp',True,'Oerlikon',None),('op3','area-airport.webp',True,'Flughafen / Kloten',None),('op4','interior.webp',True,'Flughafen / Kloten',None),('op5','acasa-suite.webp',False,'Oerlikon','acasa-suites.html')]
D=T['de']
def s(k,tag='span',cls=''): return '<%s%s data-i18n="%s">%s</%s>'%(tag,(' class="%s"'%cls) if cls else '',k,D[k],tag)
cards=''
for i,(k,img,sym,geg,link) in enumerate(CARDS):
    href=link or '/?gegend=%s#anfrage'%geg.replace(' ','%20')
    cards+='''        <article class="opt reveal%s">
          <div class="opt-img"><img src="img/%s" loading="lazy" decoding="async" alt="">%s<span class="opt-area">%s</span></div>
          <div class="opt-body">
            <h3 data-i18n="%s.t">%s</h3>
            <ul><li data-i18n="%s.f1">%s</li><li data-i18n="%s.f2">%s</li><li data-i18n="%s.f3">%s</li></ul>
            <p class="opt-price" data-i18n="%s.p">%s</p>
            <p class="opt-reg"><span data-i18n="op.reg">%s</span>: <strong data-i18n="%s.r">%s</strong></p>
            <a class="btn btn-line" href="%s" data-i18n="op.cta">%s</a>
          </div>
        </article>
'''%((' d%d'%(i%3) if i%3 else ''),img,('<span class="opt-sym" data-i18n="op.sym">%s</span>'%D['op.sym']) if sym else '','<span data-i18n="%s.a">%s</span>'%(k,D[k+'.a']),k,D[k+'.t'],k,D[k+'.f1'],k,D[k+'.f2'],k,D[k+'.f3'],k,D[k+'.p'],D['op.reg'],k,D[k+'.r'],href,D['op.cta'])
ICONS=['i-building','i-shield','i-list','i-chat']
trust=''.join('''        <div class="card reveal%s"><span class="badge"><svg class="ico" aria-hidden="true"><use href="#%s"/></svg></span><h3 data-i18n="tr.c%dt">%s</h3><p data-i18n="tr.c%d">%s</p></div>
'''%((' d%d'%i if i else ''),ICONS[i],i+1,D['tr.c%dt'%(i+1)],i+1,D['tr.c%d'%(i+1)]) for i in range(4))
block='''

  <section class="section paper" id="optionen">
    <div class="wrap">
      <div class="head reveal">
        <p class="eyebrow" data-i18n="op.eyebrow">%s</p>
        <h2 data-i18n="op.title">%s</h2>
        <p class="lead" data-i18n="op.lead">%s</p>
      </div>
      <div class="opts">
%s      </div>
    </div>
  </section>

  <section class="section" id="schutz">
    <div class="wrap">
      <div class="head reveal">
        <p class="eyebrow" data-i18n="tr.eyebrow">%s</p>
        <h2 data-i18n="tr.title">%s</h2>
      </div>
      <div class="trust">
%s      </div>
    </div>
  </section>'''%(D['op.eyebrow'],D['op.title'],D['op.lead'],cards,D['tr.eyebrow'],D['tr.title'],trust)
f=os.path.join(PUB,'index.html'); h=open(f,encoding='utf-8').read()
assert 'id="optionen"' not in h
a='</div></section>\n\n  <section class="section" id="services-home">'; assert a in h, 'anchor'
h=h.replace(a,'</div></section>'+block+'\n\n  <section class="section" id="services-home">')
open(f,'w',encoding='utf-8').write(h)
p=os.path.join(PUB,'js','more-i18n.js'); m=open(p,encoding='utf-8').read()
for l in T:
    add=''.join('%s: %s,\n'%(json.dumps(k),json.dumps(v,ensure_ascii=False)) for k,v in T[l].items())
    a='"%s": {\n'%l; assert m.count(a)==1; m=m.replace(a,a+add)
open(p,'w',encoding='utf-8').write(m)
open(os.path.join(PUB,'css','style.css'),'a',encoding='utf-8').write('''
/* Home: option cards with open prices + trust block */
.opts{display:grid;gap:20px}
.opt{display:flex;flex-direction:column;border-radius:var(--r-lg);overflow:hidden;background:var(--cream);border:1px solid var(--line);box-shadow:var(--shadow-sm)}
.opt-img{position:relative;aspect-ratio:16/10;overflow:hidden;background:var(--navy)}
.opt-img img{width:100%;height:100%;object-fit:cover}
.opt-area{position:absolute;left:14px;top:14px;padding:5px 11px;border-radius:999px;background:rgba(15,23,42,.78);color:#fff;font-size:12.5px;font-weight:700;letter-spacing:.02em}
.opt-sym{position:absolute;right:12px;bottom:10px;padding:3px 9px;border-radius:999px;background:rgba(255,255,255,.85);color:var(--navy);font-size:11.5px}
.opt-body{display:flex;flex-direction:column;flex:1;padding:20px 22px 22px}
.opt-body h3{font-family:var(--serif);font-size:21px;font-weight:600;line-height:1.25}
.opt-body ul{margin:12px 0 0;padding:0;list-style:none;font-size:14.5px;line-height:1.5;color:var(--muted)}
.opt-body li{padding-left:16px;position:relative}
.opt-body li::before{content:"";position:absolute;left:0;top:.62em;width:6px;height:6px;border-radius:50%;background:var(--red)}
.opt-price{margin-top:14px;font-family:var(--serif);font-size:19px;font-weight:600;color:var(--navy)}
.opt-reg{margin:6px 0 16px;font-size:13.5px;color:var(--muted)}
.opt-reg strong{color:var(--navy);font-weight:600}
.opt .btn{margin-top:auto;align-self:flex-start}
.trust{display:grid;gap:18px}
.trust .card{padding:24px;border-radius:var(--r-lg);background:var(--paper);border:1px solid var(--line)}
.trust .card h3{font-size:18px;margin-bottom:8px}
.trust .card p{font-size:15px;line-height:1.55;color:var(--muted)}
@media (min-width:700px){.opts{grid-template-columns:1fr 1fr}.trust{grid-template-columns:1fr 1fr}}
@media (min-width:1040px){.opts{grid-template-columns:repeat(3,1fr)}.trust{grid-template-columns:repeat(4,1fr)}}
''')
print('ok')
