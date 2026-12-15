#!/usr/bin/env python3
"""Builds the DCO Group site (SR + EN) into ./out from the content below."""
import os, html, shutil

OUT = os.path.join(os.path.dirname(__file__), '..')  # site root
SRC = os.path.join(os.path.dirname(__file__), 'src')

# ---------------------------------------------------------------- the mark
P1 = "M63 15.4 L111.75 47.1 L111.75 84.5 L105.12 88.9 L105.12 64.4 L82.6 50.1 L67.2 60.4 L66.4 66.1 L56 72.75 A10.8 10.8 0 0 1 39 63.7 A10.8 10.8 0 0 1 43.6 54.85 L63 41 Z"
P2 = "M39.9 79.2 L41.9 77.4 L52.7 84.4 L63.4 76.85 L68.1 76.5 L91 61.15 L93 62.3 L93 98.3 L65.6 117.5 L39.9 99.6 Z"
P3 = "M21.1 40.3 L22.9 37.65 L40.5 49.2 A22.72 22.72 0 0 0 37.7 75.3 L34.6 77.6 L34.6 96.3 L21.1 86.9 Z"
SH = "M21.1 86.9 L34.6 77.6 L34.6 96.3 Z"

def mark(c1='#F4A62A', c2='#F7EEDD', label=None, attrs=''):
    a = f'role="img" aria-label="{html.escape(label)}"' if label else 'aria-hidden="true"'
    st = 'stroke-width="1.6" stroke-linejoin="round"'
    return (f'<svg viewBox="14.4 14.3 104 104" {a} {attrs}>'
            f'<path data-piece d="{P1}" fill="{c1}" stroke="{c1}" {st}/>'
            f'<path data-piece d="{P2}" fill="{c2}" stroke="{c2}" {st}/>'
            f'<path data-piece d="{P3}" fill="{c2}" stroke="{c2}" {st}/>'
            f'<path data-shade d="{SH}" fill="#000" opacity=".3"/></svg>')

RG_MARK = ('<svg viewBox="22 22 88 88" aria-hidden="true"><path d="M34.5 35.1 L61.9 42.4 L61.9 73.2 L55.4 80.6 L39.2 66.4 L34.1 70 Z" fill="#A1977D"/>'
           '<path d="M34 77.5 L51.1 93.9 L34.4 98.5 Z" fill="#A1977D"/><path d="M70.2 33.4 L97.4 26 L97.5 35.6 L70.2 63.9 Z" fill="#5D584D"/>'
           '<path d="M97 51.5 L97.2 106.6 L70.4 99.4 L70.5 81.5 Z" fill="#232320"/></svg>')

# division palettes: mark colours, panel background, readable accent, text on accent buttons
DIV = {
  'io':     dict(c1='#869FE1', c2='#2E56CB', bg='#0C1321', acc='#9DB2EC', on='#0A1430'),
  'visual': dict(c1='#C13742', c2='#F1F1F1', bg='#1A1112', acc='#EE7F89', on='#2A0A0E'),
  're':     dict(c1='#B8C0D1', c2='#F8F8F8', bg='#0A2246', acc='#C5CDE0', on='#0A1830'),
  'fmcg':   dict(c1='#A9C365', c2='#EFEFEF', bg='#141512', acc='#B9D078', on='#141A08'),
  'pharma': dict(c1='#53B1A3', c2='#E4F6F4', bg='#0E1A1B', acc='#6CC7B9', on='#06201C'),
}
ORDER = ['io', 'visual', 're', 'fmcg', 'pharma']

# ---------------------------------------------------------------- copy
T = {
 'sr': dict(
  lang='sr', other='en', home='/', prefix='',
  nav=['Grupacija','DCO.io','Visual','Real Estate','FMCG','Pharma'], contact='Kontakt',
  book='Zakažite razgovor', menu='Meni', close='Zatvori', skip='Preskoči na sadržaj',
  status={'active':'Aktivno','dev':'U razvoju','prep':'U pripremi','avail':'Dostupno'},
  st_label='Status', all_div='Sve divizije', send='Pošaljite upit', open_div='Otvorite diviziju',
  prev='Prethodna divizija', next='Sledeća divizija', reply='Pišite nam i odgovorićemo u najkraćem roku.',
  footer_tag='Jedan znak. Pet pravaca.', seats='Sedišta', divisions='Divizije', products='Proizvodi',
  rights='© 2026 DCO Group. Sva prava zadržana.',
  bg='11000 Beograd, Srbija', doboj='74000 Doboj, Republika Srpska, BiH',
  facts_title='Ukratko', vision='Vizija', home_label='DCO Group, početna strana',
  m_div='Divizije', m_prod='Proizvodi', m_part='Partneri', all_div_l='Pogledajte celu grupaciju', top='Na vrh',
  privacy='Politika privatnosti', social='Pratite nas', legal='Pravno',
  ann='ReviewGate: recenzije za lokalne biznise preko NFC kartica i QR kodova', partners_l='Partneri',
  scroll='Skrolujte',
 ),
 'en': dict(
  lang='en', other='sr', home='/en/index.html', prefix='/en',
  nav=['Group','DCO.io','Visual','Real Estate','FMCG','Pharma'], contact='Contact',
  book='Book a call', menu='Menu', close='Close', skip='Skip to content',
  status={'active':'Active','dev':'In development','prep':'In preparation','avail':'Available'},
  st_label='Status', all_div='All divisions', send='Send an enquiry', open_div='Open the division',
  prev='Previous division', next='Next division', reply='Write to us and we will reply as soon as we can.',
  footer_tag='One mark. Five directions.', seats='Offices', divisions='Divisions', products='Products',
  rights='© 2026 DCO Group. All rights reserved.',
  bg='11000 Belgrade, Serbia', doboj='74000 Doboj, Republika Srpska, BiH',
  facts_title='At a glance', vision='Vision', home_label='DCO Group, home page',
  m_div='Divisions', m_prod='Products', m_part='Partners', all_div_l='See the whole group', top='Back to top',
  privacy='Privacy policy', social='Follow us', legal='Legal',
  ann='ReviewGate: reviews for local businesses through NFC cards and QR codes', partners_l='Partners',
  scroll='Scroll',
 ),
}

PAGES = {  # key -> (sr path, en path)
  'home': ('/index.html', '/en/index.html'),
  'io': ('/dco-io.html', '/en/dco-io.html'),
  'visual': ('/dco-visual.html', '/en/dco-visual.html'),
  're': ('/dco-real-estate.html', '/en/dco-real-estate.html'),
  'fmcg': ('/dco-fmcg.html', '/en/dco-fmcg.html'),
  'pharma': ('/dco-pharma.html', '/en/dco-pharma.html'),
  'contact': ('/kontakt.html', '/en/contact.html'),
  'privacy': ('/privatnost.html', '/en/privacy.html'),
}
def url(key, L):
    p = PAGES[key][0 if L == 'sr' else 1]
    return '/' if p == '/index.html' else p

MAIL = dict(info='dcogroup.info@gmail.com', office='dcogroup.office@gmail.com', sales='dcogroup.sales@gmail.com')

# ----------------------------------------------------------------- division content
D = {
 'io': {
  'sr': dict(name='DCO.io', short='Softver', tag='Softver i digitalni proizvodi', status='active', mail='sales',
    title='DCO.io — DCO Group', desc='DCO.io: softver po meri, veb-sajtovi, automatizacija poslovanja i sopstveni proizvodi ReviewGate i WMS.',
    intro='Softverska kompanija grupacije. Pravimo softver po meri, veb-sajtove i automatizaciju poslovanja, i razvijamo sopstvene proizvode.',
    home_intro='Softverska kompanija grupacije. Pravi softver po meri, veb-sajtove i automatizaciju poslovanja, i razvija sopstvene proizvode.',
    home_list=['AI softver i automatizacija poslovanja','Veb razvoj, UI/UX i digitalni marketing','Sopstveni proizvodi: ReviewGate i WMS'],
    about_h='Softver i digitalni proizvodi.',
    about=['DCO je počeo u julu 2025. kao agencija za marketing na društvenim mrežama. Iz rada sa prvim klijentima nastala je softverska kompanija: danas pravimo sajtove, automatizaciju i aplikacije za jedan konkretan posao.',
           'Iz iste radionice izlaze i naši proizvodi. ReviewGate pomaže lokalnim biznisima da prikupe recenzije, a WMS drži magacin i zalihe pod kontrolom.'],
    facts=[('Delatnost','Softver i digitalne usluge'),('Proizvodi','ReviewGate, WMS'),('Status','Aktivno'),('Sajt','dco.io')],
    serv_k='Šta radimo', serv_h='Šest usluga, jedan tim.',
    serv=[('AI softver po meri','Softver prilagođen vašem načinu rada i povezan sa alatima koje već koristite.'),
          ('Veb razvoj','Brzi, moderni sajtovi sa fokusom na brzinu, vidljivost u pretrazi i pristupačnost.'),
          ('Automatizacija poslovanja','Unos podataka, izveštaji i dokumenta koji se rade sami, bez ručnog prepisivanja.'),
          ('Digitalni marketing','Vođenje profila i kampanje koje dovode upite, a ne samo preglede.'),
          ('UI/UX dizajn','Interfejsi koji su jasni na prvi pogled, na telefonu i na računaru.'),
          ('Skalabilni sistemi','Infrastruktura koja raste zajedno sa firmom.')],
    steps_k='Kako radimo', steps_h='Četiri koraka do sistema koji radi.',
    steps=[('Razgovor','Upoznajemo vaš posao i mesto gde se gubi najviše vremena.'),('Predlog','Dobijate jasan plan, rok i cenu pre nego što išta krene.'),
           ('Izrada','Radimo u kratkim koracima i redovno pokazujemo napredak.'),('Podrška','Ostajemo uz sistem i posle isporuke.')],
    vision='Da svaka firma ima softver koji radi umesto nje, a ne još jedan alat koji mora da nauči.',
    cta='Imate posao koji softver može da preuzme?'),
  'en': dict(name='DCO.io', short='Software', tag='Software and digital products', status='active', mail='sales',
    title='DCO.io — DCO Group', desc='DCO.io: custom software, websites, business automation and our own products ReviewGate and WMS.',
    intro="The group's software company. We build custom software, websites and business automation, and develop our own products.",
    home_intro="The group's software company. It builds custom software, websites and business automation, and develops its own products.",
    home_list=['AI software and business automation','Web development, UI/UX and digital marketing','Own products: ReviewGate and WMS'],
    about_h='Software and digital products.',
    about=['DCO started in July 2025 as a social media marketing agency. Working with the first clients turned it into a software company: today we build websites, automation and applications made for one specific job.',
           'Our own products come out of the same workshop. ReviewGate helps local businesses collect reviews, and WMS keeps the warehouse and stock under control.'],
    facts=[('Field','Software and digital services'),('Products','ReviewGate, WMS'),('Status','Active'),('Website','dco.io')],
    serv_k='What we do', serv_h='Six services, one team.',
    serv=[('Custom AI software','Software shaped around the way you work and connected to the tools you already use.'),
          ('Web development','Fast, modern websites built for speed, search visibility and accessibility.'),
          ('Business automation','Data entry, reports and documents that do themselves, with no manual retyping.'),
          ('Digital marketing','Profile management and campaigns that bring enquiries, not just views.'),
          ('UI/UX design','Interfaces that are clear at first glance, on a phone and on a computer.'),
          ('Scalable systems','Infrastructure that grows together with the company.')],
    steps_k='How we work', steps_h='Four steps to a system that works.',
    steps=[('Conversation','We get to know your business and where most of the time is lost.'),('Proposal','You get a clear plan, deadline and price before anything starts.'),
           ('Build','We work in short steps and show progress regularly.'),('Support','We stay with the system after delivery.')],
    vision='For every company to have software that works for it, not one more tool it has to learn.',
    cta='Got work that software could take over?'),
 },
 'visual': {
  'sr': dict(name='DCO Visual Solutions', short='AV, nadzor i signage', tag='AV integracija, nadzor i digital signage', status='active', mail='info',
    title='DCO Visual Solutions — DCO Group', desc='DCO Visual Solutions: AV integracija, audio i video nadzor i digital signage, na Balkanu i u Evropi.',
    intro='Audio-vizuelni sistemi, nadzor i digitalni ekrani za poslovne i javne prostore, na Balkanu i u Evropi.',
    home_intro='Audio-vizuelni sistemi, nadzor i digitalni ekrani za poslovne i javne prostore, na Balkanu i u Evropi.',
    home_list=['Audio i video nadzor','Digital signage rešenja','AV integracija prostora'],
    about_h='AV integracija, nadzor i digital signage.',
    about=['DCO Visual Solutions projektuje i ugrađuje sisteme slike, zvuka i nadzora: od jednog ekrana na ulazu do kompletno opremljenog objekta. Cilj je da tehnologija u prostoru radi pouzdano i da se ne primećuje.',
           'Divizija je aktivna. Prvi završen projekat je kompletan audio i video nadzor za WJDIDO d.o.o., a tržište su Balkan i Evropa.'],
    facts=[('Delatnost','AV integracija, nadzor i digital signage'),('Tržište','Balkan i Evropa'),('Partner','DVS – Division Visual Solutions'),('Status','Aktivno')],
    serv_k='Šta radimo', serv_h='Slika, zvuk i nadzor u jednom sistemu.',
    serv=[('Video nadzor','Kamere, zvuk i snimanje povezani u jedan sistem, sa pregledom sa jednog mesta.'),
          ('Digital signage','Ekrani i softver za sadržaj koji se menja na daljinu: meniji, cene, informacije i oglasi.'),
          ('AV integracija','Slika, zvuk i upravljanje povezani u jedan sistem, za sale, lokale i cele objekte.'),
          ('Oglašavanje u zatvorenom prostoru','Mreže ekrana u objektima sa velikim prometom, kao novi kanal za oglašivače.')],
    ref=dict(k='Referentni projekat', h='Kompletan audio i video nadzor.', partner='Partner: WJDIDO d.o.o., Doboj',
             text='Postavili smo kompletan sistem audio i video nadzora u firmi za sečenje vodenim mlazom i obradu metala.',
             chips=['Video nadzor','Audio nadzor','Završen projekat']),
    spaces_k='Gde se koristi', spaces_h='Četiri vrste prostora.',
    spaces=[('Hoteli i ugostiteljstvo','Ekrani na recepciji, u salama i u restoranima.'),('Maloprodaja','Cene, akcije i poruke koje se menjaju jednim klikom.'),
            ('Poslovni prostori','Sale za sastanke u kojima sve radi iz prve.'),('Javni objekti','Informacije i navigacija za veliki broj ljudi.')],
    vision='Da svaki prostor govori jasno: slikom, zvukom i informacijom na pravom mestu.',
    cta='Opremate prostor ili vam treba nadzor?'),
  'en': dict(name='DCO Visual Solutions', short='AV, surveillance and signage', tag='AV integration, surveillance and digital signage', status='active', mail='info',
    title='DCO Visual Solutions — DCO Group', desc='DCO Visual Solutions: AV integration, audio and video surveillance and digital signage, in the Balkans and across Europe.',
    intro='Audio-visual systems, surveillance and digital screens for business and public spaces, in the Balkans and across Europe.',
    home_intro='Audio-visual systems, surveillance and digital screens for business and public spaces, in the Balkans and across Europe.',
    home_list=['Audio and video surveillance','Digital signage solutions','AV integration of spaces'],
    about_h='AV integration, surveillance and digital signage.',
    about=['DCO Visual Solutions designs and installs picture, sound and surveillance systems: from a single screen at the entrance to a fully equipped building. The aim is technology that works reliably and goes unnoticed.',
           'The division is active. Its first completed project is full audio and video surveillance for WJDIDO d.o.o., and its market is the Balkans and Europe.'],
    facts=[('Field','AV integration, surveillance and digital signage'),('Market','Balkans and Europe'),('Partner','DVS – Division Visual Solutions'),('Status','Active')],
    serv_k='What we do', serv_h='Picture, sound and surveillance in one system.',
    serv=[('Video surveillance','Cameras, audio and recording connected into one system, viewed from one place.'),
          ('Digital signage','Screens and software for content changed remotely: menus, prices, information and ads.'),
          ('AV integration','Picture, sound and control connected into one system, for rooms, venues and whole buildings.'),
          ('Indoor advertising','Screen networks in high-traffic venues, as a new channel for advertisers.')],
    ref=dict(k='Reference project', h='Full audio and video surveillance.', partner='Partner: WJDIDO d.o.o., Doboj',
             text='We installed a complete audio and video surveillance system at a water jet cutting and metalworking company.',
             chips=['Video surveillance','Audio surveillance','Completed project']),
    spaces_k='Where it is used', spaces_h='Four kinds of space.',
    spaces=[('Hotels and hospitality','Screens at reception, in halls and in restaurants.'),('Retail','Prices, offers and messages changed with one click.'),
            ('Offices','Meeting rooms where everything works first time.'),('Public buildings','Information and wayfinding for large numbers of people.')],
    vision='For every space to speak clearly: with picture, sound and information in the right place.',
    cta='Fitting out a space or need surveillance?'),
 },
 're': {
  'sr': dict(name='DCO Real Estate', short='Nekretnine', tag='Nekretnine', status='active', mail='info',
    title='DCO Real Estate — DCO Group', desc='DCO Real Estate: ulaganje u nekretnine, razvoj projekata i 3D vizualizacije.',
    intro='Ulaganje u nekretnine, razvoj projekata i 3D vizualizacije. Dugoročni stub grupacije.',
    home_intro='Ulaganje u nekretnine, razvoj projekata i 3D vizualizacije. U partnerstvu sa DOX Group.',
    home_list=['Investicije u nekretnine','Razvoj projekata','3D vizualizacije'],
    about_h='Nekretnine.',
    about=['Nekretnine su oblast u kojoj se vrednost gradi godinama. Zato DCO Real Estate vodimo strpljivo: lokaciju po lokaciju, projekat po projekat.',
           'Divizija je aktivna i radi u partnerstvu sa DOX Group, čija divizija DOX Real Estate & Investments razvija projekte u Srbiji i inostranstvu.'],
    facts=[('Delatnost','Investicije, razvoj i vizualizacije'),('Partner','DOX Group'),('Status','Aktivno')],
    serv_k='Šta radimo', serv_h='Od lokacije do vrednosti.',
    serv=[('Investicije u nekretnine','Kupovina i držanje nekretnina koje imaju dugoročnu vrednost.'),('Razvoj projekata','Vođenje projekta od ideje i lokacije do gotovog objekta.'),
          ('3D vizualizacije','Prikaz objekta pre izgradnje: zgrada, okolina, doba dana i senke.')],
    steps_k='Pristup', steps_h='Kako pristupamo projektu.',
    steps=[('Lokacija','Sve počinje od mesta: šta se oko njega dešava i kuda ide.'),('Vizija','Definišemo šta lokacija treba da postane i kome je namenjena.'),
           ('Razvoj','Projekat vodimo od ideje i papira do gotovog objekta.'),('Vrednost','Gradimo ono što vredi držati godinama.')],
    vision='Da gradimo prostore u kojima će ljudi želeti da žive i rade i za pedeset godina.',
    cta='Imate lokaciju ili projekat za razgovor?'),
  'en': dict(name='DCO Real Estate', short='Real estate', tag='Real estate', status='active', mail='info',
    title='DCO Real Estate — DCO Group', desc='DCO Real Estate: real estate investment, project development and 3D visualizations.',
    intro='Real estate investment, project development and 3D visualizations. A long-term pillar of the group.',
    home_intro='Real estate investment, project development and 3D visualizations. In partnership with DOX Group.',
    home_list=['Real estate investment','Project development','3D visualizations'],
    about_h='Real estate.',
    about=['Real estate is a field where value is built over years. That is why we run DCO Real Estate patiently: location by location, project by project.',
           'The division is active and works in partnership with DOX Group, whose division DOX Real Estate & Investments develops projects in Serbia and abroad.'],
    facts=[('Field','Investment, development and visualization'),('Partner','DOX Group'),('Status','Active')],
    serv_k='What we do', serv_h='From location to value.',
    serv=[('Real estate investment','Buying and holding property with long-term value.'),('Project development','Running a project from the idea and the site to the finished building.'),
          ('3D visualizations','Showing a building before it is built: the structure, its surroundings, time of day and shadows.')],
    steps_k='Approach', steps_h='How we approach a project.',
    steps=[('Location','Everything starts with the place: what is happening around it and where it is heading.'),('Vision','We define what the site should become and who it is for.'),
           ('Development','We take the project from idea and paperwork to a finished building.'),('Value','We build what is worth holding for years.')],
    vision='To build places where people will still want to live and work fifty years from now.',
    cta='Have a site or a project to discuss?'),
 },
 'fmcg': {
  'sr': dict(name='DCO FMCG', short='Hrana i piće', tag='Hrana i piće', status='dev', mail='info',
    title='DCO FMCG — DCO Group', desc="DCO FMCG: robne marke hrane i pića iz domaće proizvodnje. Prvi brend je Deda's.",
    intro="Robne marke hrane i pića iz domaće proizvodnje. Prvi brend je Deda's.",
    home_intro="Robne marke hrane i pića iz domaće proizvodnje. Prvi brend je Deda's.",
    home_list=["Deda's med","Deda's domaći sok od jabuke"],
    about_h='Hrana i piće.',
    about=['DCO FMCG razvija sopstvene robne marke: proizvode koji se kupuju svake nedelje i kojima se ljudi vraćaju zbog ukusa i poverenja.',
           "Prvi brend je Deda's, sa dva proizvoda na početku: medom i domaćim sokom od jabuke. Divizija je u razvoju."],
    facts=[('Delatnost','Hrana i piće'),('Prvi brend',"Deda's"),('Status','U razvoju')],
    serv_k='Šta radimo', serv_h='Od sirovine do police.',
    serv=[('Razvoj brenda','Ime, ambalaža i priča iza svakog proizvoda.'),('Domaća proizvodnja','Proizvodi od domaćih sirovina i od domaćih proizvođača.'),
          ('Put do police','Plasman u prodavnice i direktna prodaja kupcima.')],
    brand=dict(k="Brend Deda's", h='Prva dva proizvoda.', text="Deda's je brend za proizvode koji se prave onako kako ih pravi deda.",
               items=[("Deda's med",'Med iz porodičnog pčelinjaka.','MED'),("Deda's sok od jabuke",'Domaći sok od jabuke.','SOK OD JABUKE')]),
    vision='Da domaći proizvod stigne na policu sa imenom kojem se veruje.',
    cta='Zanima vas saradnja ili distribucija?'),
  'en': dict(name='DCO FMCG', short='Food and drink', tag='Food and drink', status='dev', mail='info',
    title='DCO FMCG — DCO Group', desc="DCO FMCG: food and drink brands from local production. The first brand is Deda's.",
    intro="Food and drink brands from local production. The first brand is Deda's.",
    home_intro="Food and drink brands from local production. The first brand is Deda's.",
    home_list=["Deda's honey","Deda's homemade apple juice"],
    about_h='Food and drink.',
    about=['DCO FMCG develops its own brands: products people buy every week and come back to for the taste and the trust.',
           "The first brand is Deda's, starting with two products: honey and homemade apple juice. The division is in development."],
    facts=[('Field','Food and drink'),('First brand',"Deda's"),('Status','In development')],
    serv_k='What we do', serv_h='From raw material to the shelf.',
    serv=[('Brand development','The name, the packaging and the story behind every product.'),('Local production','Products made from local ingredients by local producers.'),
          ('Route to the shelf','Placement in shops and direct sales to customers.')],
    brand=dict(k="The Deda's brand", h='The first two products.', text="Deda's is a brand for products made the way grandpa makes them.",
               items=[("Deda's honey",'Honey from the family apiary.','HONEY'),("Deda's apple juice",'Homemade apple juice.','APPLE JUICE')]),
    vision='For local products to reach the shelf under a name people trust.',
    cta='Interested in working together or distribution?'),
 },
 'pharma': {
  'sr': dict(name='DCO Pharma', short='Prirodni proizvodi', tag='Prirodni proizvodi od lekovitog bilja', status='prep', mail='info',
    title='DCO Pharma — DCO Group', desc='DCO Pharma: biljni čajevi u filter-vrećicama i srodni prirodni proizvodi.',
    intro='Biljni čajevi u filter-vrećicama i srodni prirodni proizvodi. Iz prirode, bez komplikovanja.',
    home_intro='Prirodni proizvodi od lekovitog bilja. Počinjemo od biljnih čajeva u filter-vrećicama.',
    home_list=['Biljni čajevi u filter-vrećicama','Imuno linija','Srodni prirodni proizvodi'],
    about_h='Prirodni proizvodi.',
    about=['DCO Pharma priprema liniju prirodnih proizvoda od lekovitog bilja. Počinjemo od čajeva u filter-vrećicama, među kojima je i imuno linija, a zatim širimo ponudu na srodne proizvode.',
           'Divizija je u pripremi. Detalje o proizvodima objavićemo pred izlazak na tržište.'],
    facts=[('Delatnost','Prirodni proizvodi od lekovitog bilja'),('Prva linija','Čajevi u filter-vrećicama'),('Status','U pripremi')],
    serv_k='Linije proizvoda', serv_h='Prirodno, od prve vrećice.',
    serv=[('Čajevi u filter-vrećicama','Biljne mešavine spremne za svakodnevnu upotrebu.'),('Imuno linija','Čajne mešavine iz prve serije proizvoda.'),
          ('Srodni prirodni proizvodi','Proširenje ponude posle čajeva.')],
    nat=dict(k='Prirodno', h='Iz prirode, u šolju.', text='Polazimo od bilja koje ljudi na ovim prostorima koriste generacijama i pakujemo ga tako da bude lako za svaki dan.',
             chips=['Lekovito bilje','Filter-vrećice','Bez komplikovanja'], box=('Biljni čaj','IMUNO LINIJA')),
    vision='Da prirodno bude prvi izbor, a ne alternativa.',
    cta='Zanima vas saradnja ili distribucija?'),
  'en': dict(name='DCO Pharma', short='Natural products', tag='Natural products from medicinal herbs', status='prep', mail='info',
    title='DCO Pharma — DCO Group', desc='DCO Pharma: herbal teas in tea bags and related natural products.',
    intro='Herbal teas in tea bags and related natural products. From nature, kept simple.',
    home_intro='Natural products from medicinal herbs. We start with herbal teas in tea bags.',
    home_list=['Herbal teas in tea bags','Immune line','Related natural products'],
    about_h='Natural products.',
    about=['DCO Pharma is preparing a line of natural products from medicinal herbs. We start with teas in tea bags, including an immune line, and then extend the range to related products.',
           'The division is in preparation. We will publish product details ahead of the market launch.'],
    facts=[('Field','Natural products from medicinal herbs'),('First line','Teas in tea bags'),('Status','In preparation')],
    serv_k='Product lines', serv_h='Natural, from the first tea bag.',
    serv=[('Teas in tea bags','Herbal blends ready for everyday use.'),('Immune line','Tea blends from the first product series.'),
          ('Related natural products','Extending the range after the teas.')],
    nat=dict(k='Natural', h='From nature to the cup.', text='We start from herbs people in this region have used for generations and pack them so they are easy to use every day.',
             chips=['Medicinal herbs','Tea bags','Kept simple'], box=('Herbal tea','IMMUNE LINE')),
    vision='For natural to be the first choice, not the alternative.',
    cta='Interested in working together or distribution?'),
 },
}

HOME = {
 'sr': dict(title='DCO Group — početna strana', desc='DCO Group je holding koji razvija kompanije u softveru, vizuelnim sistemima, nekretninama, hrani i prirodnim proizvodima.',
   meta=[('Holding','ideja iz 2021.'),('Osnovan','jul 2025.'),('Sedišta','Beograd i Doboj')],
   h1='Gradimo kompanije oko potreba koje traju.',
   lede='DCO Group razvija kompanije u softveru, vizuelnim sistemima, nekretninama, hrani i prirodnim proizvodima. Jedan znak, pet pravaca, isti standard.',
   cta1='Upoznajte divizije',
   v_k='Vizija', v_h='Biramo oblasti koje će postojati i za sto godina.',
   v_p='Ideja o grupaciji nastala je 2021. godine, a DCO je osnovan u julu 2025. Pod jednim znakom razvijamo pet kompanija, svaku u oblasti u kojoj potreba ne prolazi: ljudi će uvek raditi, graditi, jesti i čuvati zdravlje.',
   pr=[('Trajne potrebe','Ulazimo samo u oblasti koje će postojati i za sto godina: softver, prostor, hrana, zdravlje i komunikacija.'),
       ('Jedan standard','Svaka divizija nosi isti znak i isti nivo izrade, od prve ponude do isporuke.'),
       ('Softver u osnovi','DCO.io gradi alate na koje se oslanja svaka nova divizija, pa nijedna ne kreće od nule.')],
   figs=[('50+','klijenata kroz sve divizije'),('5','divizija pod jednim znakom'),('2','softverska proizvoda u radu'),('2021','godina kada je nastala ideja')],
   d_k='Divizije', d_h='Pet pravaca pod jednim znakom.',
   p_k='Proizvodi', p_h='Softver koji već radi.', p_p='Dva proizvoda iz DCO.io.', p_from='Proizvod DCO.io',
   prods=[('ReviewGate','active','Recenzije za lokalne biznise. NFC kartice i QR kodovi koji gosta vode pravo do recenzije.','NFC kartice, QR kodovi, mesečna pretplata'),
          ('WMS','avail','Magacin i zalihe pod kontrolom. Stanje robe, ulazi i izlazi na jednom mestu.','Magacin, zalihe, prilagođeno firmi')],
   pa_k='Partneri', pa_h='Kompanije uz koje rastemo.', pa_p='Partneri i klijenti sa kojima delimo projekte, od obrade metala do nekretnina i AV sistema.',
   partners=[('wjdido','WJDIDO d.o.o.','Doboj, Bosna i Hercegovina','Sečenje vodenim mlazom i obrada metala, uključujući delove za VipPa parking tornjeve.','Jedan od glavnih partnera grupacije. Naš projekat: kompletan audio i video nadzor.','https://wjdido.com','wjdido.com'),
             ('vippa','VipPa Group','Novi Sad, Srbija','Vertikalni parking tornjevi.','Partner grupacije.','https://vippa-group.com','vippa-group.com'),
             ('dox','DOX Group','Beograd, Srbija','Holding sa divizijama za robu široke potrošnje, farmaciju, nekretnine i ugostiteljstvo.','Partner DCO Real Estate, kroz DOX Real Estate & Investments.','https://dox-group.com','dox-group.com'),
             ('dvs','DVS – Division Visual Solutions','Beograd, Srbija','Profesionalna audio-vizuelna i ICT rešenja: kontrolne sobe, digital signage i AV upravljanje.','Partner DCO Visual Solutions.','https://dvs.rs','dvs.rs')],
   s_k='Priča', s_h='Od ideje do grupacije.',
   story=[('2021','Ideja','U vreme globalne krize nastaje ideja o grupaciji.'),('2025','Osnivanje','U julu 2025. DCO počinje kao agencija za marketing na društvenim mrežama.'),
          ('2026','Prvi proizvodi','ReviewGate dobija prve klijente, a WMS izlazi iz razvoja.'),('2026','Grupacija','DCO postaje DCO Group: jedan znak i pet divizija.')],
   c_h='Razgovarajmo.', c_p='Za saradnju i partnerstva javite nam se.', c_all='Svi kontakti',
   mails=[('Opšti upiti','info','Sve o grupaciji i divizijama.'),('Kancelarija','office','Administracija, partnerstva i dokumentacija.'),('Prodaja','sales','Ponude i upiti za usluge i proizvode.')]),
 'en': dict(title='DCO Group — home', desc='DCO Group is a holding that builds companies in software, visual systems, real estate, food and natural products.',
   meta=[('Holding','an idea from 2021'),('Founded','July 2025'),('Offices','Belgrade and Doboj')],
   h1='We build companies around needs that last.',
   lede='DCO Group builds companies in software, visual systems, real estate, food and natural products. One mark, five directions, one standard.',
   cta1='Meet the divisions',
   v_k='Vision', v_h='We choose fields that will still exist in a hundred years.',
   v_p='The idea for the group dates back to 2021, and DCO was founded in July 2025. Under one mark we are building five companies, each in a field where the need never goes away: people will always work, build, eat and look after their health.',
   pr=[('Lasting needs','We only enter fields that will still exist in a hundred years: software, space, food, health and communication.'),
       ('One standard','Every division carries the same mark and the same level of craft, from first quote to delivery.'),
       ('Software at the core','DCO.io builds the tools every new division relies on, so none of them starts from zero.')],
   figs=[('50+','clients across all divisions'),('5','divisions under one mark'),('2','software products in use'),('2021','the year the idea was born')],
   d_k='Divisions', d_h='Five directions under one mark.',
   p_k='Products', p_h='Software that already works.', p_p='Two products from DCO.io.', p_from='A DCO.io product',
   prods=[('ReviewGate','active','Reviews for local businesses. NFC cards and QR codes that take a guest straight to the review.','NFC cards, QR codes, monthly subscription'),
          ('WMS','avail','Warehouse and stock under control. Stock levels, goods in and goods out in one place.','Warehouse, stock, tailored to the company')],
   pa_k='Partners', pa_h='Companies we grow alongside.', pa_p='Partners and clients we share projects with, from metalworking to real estate and AV systems.',
   partners=[('wjdido','WJDIDO d.o.o.','Doboj, Bosnia and Herzegovina','Water jet cutting and metalworking, including parts for VipPa parking towers.',"One of the group's main partners. Our project: full audio and video surveillance.",'https://wjdido.com','wjdido.com'),
             ('vippa','VipPa Group','Novi Sad, Serbia','Vertical parking towers.','Partner of the group.','https://vippa-group.com','vippa-group.com'),
             ('dox','DOX Group','Belgrade, Serbia','A holding with divisions for consumer goods, pharma, real estate and hospitality.','Partner of DCO Real Estate, through DOX Real Estate & Investments.','https://dox-group.com','dox-group.com'),
             ('dvs','DVS – Division Visual Solutions','Belgrade, Serbia','Professional audio-visual and ICT solutions: control rooms, digital signage and AV control.','Partner of DCO Visual Solutions.','https://dvs.rs','dvs.rs')],
   s_k='Story', s_h='From an idea to a group.',
   story=[('2021','The idea','The idea for the group takes shape during a global crisis.'),('2025','Founding','In July 2025, DCO starts as a social media marketing agency.'),
          ('2026','First products','ReviewGate gets its first clients, and WMS comes out of development.'),('2026','The group','DCO becomes DCO Group: one mark and five divisions.')],
   c_h="Let's talk.", c_p='Get in touch about working together and partnerships.', c_all='All contacts',
   mails=[('General enquiries','info','Everything about the group and its divisions.'),('Office','office','Administration, partnerships and paperwork.'),('Sales','sales','Quotes and enquiries about services and products.')]),
}

CONTACT = {
 'sr': dict(title='Kontakt — DCO Group', desc='Kontakt DCO Group: mejl adrese, sedišta u Beogradu i Doboju i Instagram profili divizija.',
   h1='Razgovarajmo.', lede='Pišite nam na adresu koja odgovara vašem upitu. Odgovaramo u najkraćem roku.',
   seats_k='Sedišta', seats_h='Dva grada, jedna grupacija.',
   cities=[('Srbija','Beograd','11000 Beograd, Srbija'),('Bosna i Hercegovina','Doboj','74000 Doboj, Republika Srpska, BiH')],
   ig_k='Instagram', ig_h='Pratite svaku diviziju.'),
 'en': dict(title='Contact — DCO Group', desc='Contact DCO Group: email addresses, offices in Belgrade and Doboj and the Instagram accounts of each division.',
   h1="Let's talk.", lede='Write to the address that fits your enquiry. We reply as soon as we can.',
   seats_k='Offices', seats_h='Two cities, one group.',
   cities=[('Serbia','Belgrade','11000 Belgrade, Serbia'),('Bosnia and Herzegovina','Doboj','74000 Doboj, Republika Srpska, BiH')],
   ig_k='Instagram', ig_h='Follow every division.'),
}
FORM = {
 'sr': dict(h='Pošaljite poruku', note='Klikom na dugme otvara se vaš program za e-poštu sa popunjenom porukom, a vi je šaljete.',
   name='Ime i prezime', mail='E-pošta', topic='Tema', msg='Poruka', send='Otvori poruku',
   err='Popunite ime, ispravnu e-adresu i poruku.', ok='Poruka je otvorena u vašem programu za e-poštu. Pošaljite je odatle.'),
 'en': dict(h='Send a message', note='The button opens your email app with the message filled in, and you send it from there.',
   name='Full name', mail='Email', topic='Topic', msg='Message', send='Open message',
   err='Fill in your name, a valid email address and a message.', ok='The message is open in your email app. Send it from there.'),
}
IG = [('DCO Group','dco_group',None),('DCO.io','dco.io','io'),('DCO Visual Solutions','dco.visual','visual'),('DCO Real Estate','dco.realestate','re'),
      ('DCO FMCG','dco.fmcg','fmcg'),('DCO Pharma','dco.pharma','pharma'),('ReviewGate','review.gate','rg')]

e = html.escape

# ----------------------------------------------------------------- shared chrome
def head(L, title, desc, key):
    alt = url(key, 'en' if L == 'sr' else 'sr') if key in PAGES else None
    alts = ''
    if key in PAGES:
        alts = (f'<link rel="alternate" hreflang="sr" href="https://dco-group.vercel.app{url(key,"sr")}">'
                f'<link rel="alternate" hreflang="en" href="https://dco-group.vercel.app{url(key,"en")}">')
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#15131a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DCO Group">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="/og.png">
<meta name="twitter:card" content="summary_large_image">
{alts}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/lenis@1/dist/lenis.css">
<link rel="stylesheet" href="/assets/site.css?v=4">
</head>
<body>
<a class="skip" href="#main">{e(T[L]["skip"])}</a>
'''

def header(L, key):
    t = T[L]
    cur = lambda k: ' aria-current="page"' if k == key else ''
    home = url('home', L)
    mega = ''.join(f'''<a class="mega__item" href="{url(k,L)}"{cur(k)} style="--c:{DIV[k]["acc"]}"><span class="mega__mark" style="background:{DIV[k]["bg"]}">{mark(DIV[k]["c1"], DIV[k]["c2"])}</span>
<span class="mega__txt"><b>{e(D[k][L]["name"])}</b><span>{e(D[k][L]["tag"])}</span></span><span class="pill" style="--div:{DIV[k]["acc"]}">{e(t["status"][D[k][L]["status"]])}</span></a>''' for k in ORDER)
    div_active = ' is-active' if key in ORDER else ''
    sw_sr = url(key, 'sr') if key in PAGES else '/'
    sw_en = url(key, 'en') if key in PAGES else '/en/index.html'
    lang = (f'<div class="lang"><a href="{sw_sr}" hreflang="sr" lang="sr" aria-label="Srpski"{" aria-current=\"true\"" if L=="sr" else ""}>SR</a>'
            f'<a href="{sw_en}" hreflang="en" lang="en" aria-label="English"{" aria-current=\"true\"" if L=="en" else ""}>EN</a></div>')
    dl = (f'<a class="d-link" href="{home}"{cur("home")}>{e(t["nav"][0])}</a>'
          + f'<p class="d-label">{e(t["m_div"])}</p>'
          + ''.join(f'<a class="d-sub" href="{url(k,L)}"{cur(k)}><span class="mega__mark" style="background:{DIV[k]["bg"]}">{mark(DIV[k]["c1"], DIV[k]["c2"])}</span>{e(D[k][L]["name"])}</a>' for k in ORDER)
          + f'<a class="d-link" href="{home}#proizvodi">{e(t["m_prod"])}</a><a class="d-link" href="{home}#partneri">{e(t["m_part"])}</a>'
          + f'<a class="d-link" href="{url("contact",L)}"{cur("contact")}>{e(t["contact"])}</a>')
    chev = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    return f'''<header class="head"><div class="wrap head__in">
<a class="brand" href="{home}" aria-label="{e(t["home_label"])}">{mark()}<span>DCO <i>Group</i></span></a>
<nav class="nav" aria-label="{"Glavna navigacija" if L=="sr" else "Main navigation"}">
<a href="{home}"{cur("home")}>{e(t["nav"][0])}</a>
<div class="has-mega{div_active}"><button type="button" class="nav__btn" aria-expanded="false" aria-controls="mega">{e(t["m_div"])}{chev}</button>
<div class="mega" id="mega"><div class="mega__grid">{mega}</div></div></div>
<a href="{home}#proizvodi">{e(t["m_prod"])}</a><a href="{home}#partneri">{e(t["m_part"])}</a>
<a href="{url("contact",L)}"{cur("contact")}>{e(t["contact"])}</a>
</nav>
{lang}
<a class="btn" href="{url("contact",L)}">{e(t["book"])}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="drawer">{e(t["menu"])}<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 9h16M4 15h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
</div><div class="progress" aria-hidden="true"><i></i></div></header>
<div class="drawer" id="drawer"><div class="drawer__in">{dl}</div>{lang}</div>
'''

def footer(L):
    t = T[L]
    divs = ''.join(f'<li><a href="{url(k,L)}">{e(D[k][L]["name"])}</a></li>' for k in ORDER)
    io = url('io', L)
    return f'''<footer class="foot"><div class="wrap">
<div class="foot__grid">
<div><a class="brand" href="{url("home",L)}" aria-label="{e(t["home_label"])}" style="margin-bottom:16px">{mark()}<span>DCO <i>Group</i></span></a>
<p class="small" style="margin-bottom:20px">{e(t["footer_tag"])}</p>
<h4>{e(t["seats"])}</h4><ul><li><span>{e(t["bg"])}</span></li><li><span>{e(t["doboj"])}</span></li></ul></div>
<div><h4>{e(t["divisions"])}</h4><ul>{divs}</ul></div>
<div><h4>{e(t["products"])}</h4><ul><li><a href="{io}">ReviewGate</a></li><li><a href="{io}">WMS</a></li></ul></div>
<div><h4>{e(t["contact"])}</h4><ul>
<li><a href="mailto:{MAIL["info"]}">{MAIL["info"]}</a></li><li><a href="mailto:{MAIL["office"]}">{MAIL["office"]}</a></li>
<li><a href="mailto:{MAIL["sales"]}">{MAIL["sales"]}</a></li></ul>
<h4 style="margin-top:22px">{e(t["social"])}</h4><ul class="socials">{"".join(f'<li><a href="https://www.instagram.com/{h}" target="_blank" rel="noopener">@{h}</a></li>' for _, h, _k in IG[:4])}</ul></div>
</div>
<div class="foot__bottom"><span>{e(t["rights"])}</span><span class="foot__links"><a href="{url("privacy",L)}">{e(t["privacy"])}</a><a href="{url("contact",L)}">{e(t["contact"])}</a><span>dco-group.com</span></span></div>
</div></footer>
<a class="totop" href="#main" aria-label="{e(t["top"])}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></a>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/ScrollTrigger.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/SplitText.min.js" defer></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1/dist/lenis.min.js" defer></script>
<script src="/assets/site.js?v=4" defer></script>
</body>
</html>
'''

def kicker(text, color=None):
    st = f' style="--k:{color}"' if color else ''
    return f'<p class="kicker"{st}><span class="kdot"></span>{e(text)}</p>'

def count_attrs(v):
    """'50+' -> data-count=50 data-suffix='+'; years count up from a nearby year."""
    num = ''.join(ch for ch in v if ch.isdigit())
    suf = v[len(num):] if v.startswith(num) else ''
    frm = str(int(num) - 25) if len(num) == 4 else '0'
    return f'data-count="{num}" data-from="{frm}" data-suffix="{e(suf)}"'

def product_cards(L, h):
    t = T[L]
    rgw = RG_MARK.replace('aria-hidden="true">', 'aria-hidden="true" class="pc__wm">', 1)
    rgb = RG_MARK
    tags = lambda f: ''.join(f'<span>{e(x.strip())}</span>' for x in f.split(','))
    (n1, s1, t1, f1), (n2, s2, t2, f2) = h['prods']
    return f'''<div class="pcards">
<article class="pc pc--rg">{rgw}
<div class="pc__top"><span class="pc__badge" style="background:#F0EFEB">{rgb}</span><span class="pc__from">{e(h["p_from"])}</span><span class="pc__st">{e(t["status"][s1])}</span></div>
<h3>{e(n1)}</h3><p>{e(t1)}</p><p class="pc__tags">{tags(f1)}</p></article>
<article class="pc pc--wms"><span class="pc__glow"></span>
<div class="pc__top"><span class="pc__badge" style="background:#0C1321;box-shadow:inset 0 0 0 1px rgba(134,159,225,.4)">{mark("#869FE1", "#2E56CB")}</span><span class="pc__from">{e(h["p_from"])}</span><span class="pc__st">{e(t["status"][s2])}</span></div>
<h3>{e(n2)}</h3><p>{e(t2)}</p><p class="pc__tags">{tags(f2)}</p></article>
</div>'''

ARROW_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def home(L):
    t, h = T[L], HOME[L]
    arrow = ARROW_SVG
    meta = ''.join(f'<span>{e(a)} <b>{e(b)}</b></span>' for a, b in h['meta'])
    pills = ''.join(f'<a class="hpill" href="{url(k,L)}" style="--c:{DIV[k]["acc"]}">{mark(DIV[k]["c1"], DIV[k]["c2"])}{e(D[k][L]["name"])}</a>' for k in ORDER)
    mq_items = ''.join(f'<span class="mq-item" style="--c:{DIV[k]["acc"]}">{mark(DIV[k]["c1"], DIV[k]["c2"])}<b>{e(D[k][L]["name"])}</b><i>{e(D[k][L]["short"])}</i></span>' for k in ORDER)
    marquee = f'<div class="marquee" aria-hidden="true"><div class="mq-track">{mq_items*2}</div><div class="mq-track">{mq_items*2}</div></div>'
    pr = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in h['pr'])
    fcol = ['#F4A62A', '#9DB2EC', '#B9D078', '#EE7F89']
    figs = ''.join(f'<div style="--c:{fcol[j]}"><b {count_attrs(a)}>{e(a)}</b><span>{e(b)}</span></div>' for j, (a, b) in enumerate(h['figs']))
    blocks, faces = '', ''
    for i, k in enumerate(ORDER):
        d, c = D[k][L], DIV[k]
        lis = ''.join(f'<li>{e(x)}</li>' for x in d['home_list'])
        blocks += f'''<article class="div-block" style="--div:{c["acc"]}">
<span class="mini" style="background:{c["bg"]}">{mark(c["c1"], c["c2"])}</span>
<p class="status"><span class="num">0{i+1}</span><span class="pill">{e(t["status"][d["status"]])}</span></p>
<h3>{e(d["name"])}</h3><p class="tag">{e(d["tag"])}</p>
<p class="body">{e(d["home_intro"])}</p><ul>{lis}</ul>
<p style="margin-top:10px"><a class="btn btn--div" href="{url(k,L)}">{e(t["open_div"])}<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></a></p></article>'''
        faces += f'''<div class="panel-face{" is-on" if i==0 else ""}" style="--c1:{c["c1"]};--acc:{c["acc"]};background:radial-gradient(120% 90% at 70% 20%, {c["c1"]}55 0%, transparent 55%),radial-gradient(90% 80% at 10% 100%, {c["c2"]}22 0%, transparent 60%),{c["bg"]}">
<span class="pbig">0{i+1}</span><span class="ring r1"></span><span class="ring r2"></span>{mark(c["c1"], c["c2"], label=d["name"])}
<span class="pname">{e(d["name"])}<em>{e(d["tag"])}</em></span><span class="pnum pill" style="--div:{c["acc"]}">{e(t["status"][d["status"]])}</span></div>'''
    prods = product_cards(L, h)
    parts, logos = '', ''
    for img, name, where, what, rel, href, label in h['partners']:
        alt = e(name.split(" d.o.o.")[0].split(" –")[0])
        bg = '#072322' if img == 'vippa' else '#fff'
        logos += f'<span class="lg" style="background:{bg}"><img src="/assets/partners/{img}.png" alt="" loading="lazy"></span>'
        parts += f'''<article class="partner pcard2"><div class="plate" style="background:{bg}"><img src="/assets/partners/{img}.png" alt="{alt}" loading="lazy"></div>
<h3>{e(name)}</h3><p class="where">{e(where)}</p><p>{e(what)}</p><p class="rel">{e(rel)}</p>
<a class="link" href="{href}" target="_blank" rel="noopener">{e(label)}</a></article>'''
    logo_mq = f'<div class="marquee marquee--logos" aria-hidden="true"><div class="mq-track">{logos*4}</div><div class="mq-track">{logos*4}</div></div>'
    scol = ['#F4A62A', '#EE7F89', '#9DB2EC', '#B9D078']
    story = ''.join(f'<div class="tl" style="--c:{scol[j]}"><b {count_attrs(y)}>{e(y)}</b><h3>{e(a)}</h3><p>{e(b)}</p></div>' for j, (y, a, b) in enumerate(h['story']))
    mails = ''.join(f'<a href="mailto:{MAIL[m]}"><span class="k">{e(a)}</span><span class="v">{MAIL[m]}</span><span class="d">{e(d)}</span></a>' for a, m, d in h['mails'])
    talk_rows = ''.join(f'<a class="talk__row" href="mailto:{MAIL[m]}"><span>{e(a)}</span><b>{MAIL[m]}</b></a>' for a, m, d in h['mails'])
    trust = ''.join(f'<a class="trust__lg" href="#partneri" style="background:{"#072322" if p[0]=="vippa" else "#fff"}"><img src="/assets/partners/{p[0]}.png" alt="{e(p[1].split(" d.o.o.")[0].split(" –")[0])}"></a>' for p in h['partners'])
    return head(L, h['title'], h['desc'], 'home') + header(L, 'home') + f'''<main id="main">
<section class="hero"><div class="aura" aria-hidden="true"><i class="a1"></i><i class="a2"></i><i class="a3"></i><i class="a4"></i></div><div class="grid-bg" aria-hidden="true"></div>
<div class="wrap hero__grid">
<div>
<a class="ann" href="{url("io",L)}" data-after><span class="ann__tag">{"Novo" if L=="sr" else "New"}</span><span>{e(t["ann"].split(" preko ")[0].split(" through ")[0])}<span class="ann__more"> {e(t["ann"][len(t["ann"].split(" preko ")[0].split(" through ")[0])+1:])}</span></span>{arrow}</a>
<h1 class="display" data-split>{e(h["h1"])}</h1>
<div class="hero__copy"><p class="lede" data-after>{e(h["lede"])}</p>
<div class="btns" data-after><a class="btn" href="#divizije">{e(h["cta1"])}{arrow}</a><a class="btn btn--line" href="{url("contact",L)}">{e(t["book"])}</a></div>
<div class="trust" data-after><span>{e(t["partners_l"])}</span>{trust}</div></div>
</div>
<div class="mark-stage"><span class="orbit o1"></span><span class="orbit o2"></span>
{"".join(f'<a class="sat s{j+1}" href="{url(k,L)}" style="--c:{DIV[k]["acc"]}" aria-label="{e(D[k][L]["name"])}"><i></i><em>{e(D[k][L]["name"])}</em></a>' for j, k in enumerate(ORDER))}
{mark(label="DCO Group", attrs='data-mark')}</div>
<a class="scroll-cue" href="#vizija" aria-label="{e(t["scroll"])}"><span></span>{e(t["scroll"])}</a></div></section>

{marquee}

<section class="sec" id="vizija"><div class="wrap">
<div class="split">
<div data-reveal>{kicker(h["v_k"], "#F4A62A")}<h2 class="h2">{e(h["v_h"])}</h2></div>
<div data-reveal><p class="lede" style="margin-bottom:40px">{e(h["v_p"])}</p><dl class="principles">{pr}</dl></div>
</div>
<div class="figures">{figs}</div>
</div></section>

<section class="sec sec--line" id="divizije"><div class="wrap">
<div class="sec-head" data-reveal><div>{kicker(h["d_k"], "#9DB2EC")}<h2 class="h2">{e(h["d_h"])}</h2></div></div>
<div class="divs"><div class="divs__list">{blocks}</div><div class="divs__panel" aria-hidden="true">{faces}</div></div>
</div></section>

<section class="sec sec--alt sec--glow" id="proizvodi"><div class="wrap">
<div class="sec-head" data-reveal><div>{kicker(h["p_k"], "#F4A62A")}<h2 class="h2">{e(h["p_h"])}</h2></div><p class="body">{e(h["p_p"])}</p></div>
{prods}
</div></section>

<section class="sec"><div class="wrap">
<div class="sec-head" data-reveal id="partneri"><div>{kicker(h["pa_k"], "#B9D078")}<h2 class="h2">{e(h["pa_h"])}</h2></div><p class="body">{e(h["pa_p"])}</p></div>
</div>{logo_mq}<div class="wrap" style="margin-top:clamp(40px,5vw,70px)">
<div class="partners">{parts}</div>
</div></section>

<section class="sec sec--alt"><div class="wrap">
<div class="sec-head" data-reveal><div>{kicker(h["s_k"], "#EE7F89")}<h2 class="h2">{e(h["s_h"])}</h2></div></div>
<div class="timeline"><div class="timeline__rail"><div class="timeline__fill"></div></div>{story}</div>
</div></section>

<section class="sec" id="kontakt"><div class="wrap">
<div class="talk" data-reveal>
<span class="talk__mark" aria-hidden="true">{mark("#1A1420", "#1A1420")}</span>
<div class="talk__l"><p class="talk__k">{e(t["contact"])}</p><h2 class="talk__h">{e(h["c_h"])}</h2><p class="talk__p">{e(h["c_p"])}</p>
<a class="btn btn--dark" href="{url("contact",L)}">{e(h["c_all"])}{arrow}</a></div>
<div class="talk__r">{talk_rows}
<div class="talk__row talk__row--seat"><span>{e(t["seats"])}</span><b>{e(t["bg"])}</b><b>{e(t["doboj"])}</b></div></div>
</div></div></section>
</main>
''' + footer(L)

# ----------------------------------------------------------------- division art
def art_visual(c):
    return f'''<svg viewBox="0 0 480 300" role="img" aria-label="Kamera i ekran sa četiri prikaza">
<rect width="480" height="300" fill="{c["bg"]}"/>
<g fill="none" stroke="rgba(241,241,241,.16)"><path d="M0 240H480M0 60H480"/></g>
<g transform="translate(70 70)"><rect x="0" y="22" width="16" height="60" rx="4" fill="#4a4344"/><rect x="14" y="42" width="40" height="12" rx="6" fill="#5a5253"/>
<g transform="rotate(8 90 48)"><rect x="40" y="24" width="120" height="50" rx="16" fill="#f1f1f1"/><rect x="146" y="28" width="28" height="42" rx="9" fill="#2a2627"/>
<circle cx="160" cy="49" r="11" fill="#16110f" stroke="{c["c1"]}" stroke-width="3"/><circle cx="160" cy="49" r="3.5" fill="{c["acc"]}"/></g></g>
<g transform="translate(270 92)"><rect width="160" height="112" rx="10" fill="#1e1a1b" stroke="rgba(238,127,137,.5)"/>
<g fill="#2b2526"><rect x="10" y="10" width="66" height="42" rx="5"/><rect x="84" y="10" width="66" height="42" rx="5"/><rect x="10" y="60" width="66" height="42" rx="5"/><rect x="84" y="60" width="66" height="42" rx="5"/></g>
<rect x="10" y="10" width="66" height="42" rx="5" fill="none" stroke="{c["c1"]}" stroke-width="2"/><circle cx="19" cy="19" r="3" fill="{c["c1"]}"/>
<rect x="68" y="112" width="24" height="14" fill="#3a3536"/><rect x="46" y="126" width="68" height="6" rx="3" fill="#4a4344"/></g>
</svg>'''

def art_jar(c, label):
    return f'''<svg viewBox="0 0 480 300" role="img" aria-label="Deda's {e(label.lower())}"><rect width="480" height="300" fill="{c["bg"]}"/>
<ellipse cx="240" cy="266" rx="96" ry="9" fill="#000" opacity=".45"/>
<rect x="170" y="84" width="140" height="176" rx="30" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.4)" stroke-width="2"/>
<rect x="178" y="110" width="124" height="142" rx="23" fill="#E2A42C"/><rect x="178" y="110" width="124" height="26" rx="13" fill="#F1C050"/>
<rect x="188" y="68" width="104" height="22" rx="6" fill="rgba(255,255,255,.1)" stroke="rgba(255,255,255,.4)" stroke-width="2"/>
<rect x="180" y="40" width="120" height="34" rx="9" fill="#EFEFEF"/><rect x="180" y="60" width="120" height="6" fill="{c["c1"]}"/>
<rect x="190" y="146" width="100" height="78" rx="10" fill="#F7F4EA"/>
<text x="240" y="181" text-anchor="middle" font-family="Archivo,sans-serif" font-size="23" font-weight="600" fill="#1F2A12">Deda's</text>
<rect x="216" y="191" width="48" height="2" fill="#7E9A3C"/>
<text x="240" y="211" text-anchor="middle" font-family="Archivo,sans-serif" font-size="10" font-weight="600" letter-spacing="3" fill="#4E6A22">{e(label)}</text></svg>'''

def art_bottle(c, label):
    words = label.split(' ')
    lines = [' '.join(words[:2]), ' '.join(words[2:])] if len(words) > 2 else [label]
    lab = ''.join(f'<text x="240" y="{209+11*j}" text-anchor="middle" font-family="Archivo,sans-serif" font-size="7" font-weight="600" letter-spacing="1.4" fill="#4E6A22">{e(l)}</text>' for j, l in enumerate(lines))
    return f'''<svg viewBox="0 0 480 300" role="img" aria-label="Deda's {e(label.lower())}"><rect width="480" height="300" fill="{c["bg"]}"/>
<ellipse cx="240" cy="268" rx="70" ry="8" fill="#000" opacity=".45"/>
<path d="M222 58H258V92C258 112 284 118 284 144V242A18 18 0 0 1 266 260H214A18 18 0 0 1 196 242V144C196 118 222 112 222 92Z" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.4)" stroke-width="2"/>
<path d="M227 104H253C255 122 277 126 277 146V240A13 13 0 0 1 264 253H216A13 13 0 0 1 203 240V146C203 126 225 122 227 104Z" fill="#D8A53A"/>
<rect x="216" y="34" width="48" height="28" rx="7" fill="#EFEFEF"/><rect x="216" y="50" width="48" height="5" fill="{c["c1"]}"/>
<rect x="206" y="160" width="68" height="72" rx="9" fill="#F7F4EA"/>
<text x="240" y="188" text-anchor="middle" font-family="Archivo,sans-serif" font-size="16" font-weight="600" fill="#1F2A12">Deda's</text>
<rect x="224" y="195" width="32" height="1.6" fill="#7E9A3C"/>
{lab}</svg>'''

def art_tea(c, name, line):
    return f'''<svg viewBox="0 0 480 300" role="img" aria-label="{e(name)}, {e(line.lower())}"><rect width="480" height="300" fill="{c["bg"]}"/>
<ellipse cx="206" cy="264" rx="104" ry="9" fill="#000" opacity=".45"/>
<polygon points="134,70 278,70 292,92 120,92" fill="#1C4A43" stroke="rgba(83,177,163,.7)" stroke-width="1.5"/>
<rect x="120" y="92" width="172" height="166" rx="10" fill="#12302C" stroke="rgba(83,177,163,.7)" stroke-width="1.5"/>
<rect x="120" y="116" width="172" height="5" fill="{c["c1"]}"/>
<path d="M0 0C10-18 34-18 44 0 34 18 10 18 0 0Z" transform="translate(184 150)" fill="{c["c1"]}"/>
<text x="206" y="196" text-anchor="middle" font-family="Archivo,sans-serif" font-size="24" font-weight="600" fill="#E4F6F4">{e(name)}</text>
<text x="206" y="217" text-anchor="middle" font-family="Archivo,sans-serif" font-size="9.5" font-weight="600" letter-spacing="2.4" fill="{c["acc"]}">{e(line)}</text>
<text x="206" y="245" text-anchor="middle" font-family="Archivo,sans-serif" font-size="8" font-weight="600" letter-spacing="2.4" fill="rgba(228,246,244,.7)">DCO PHARMA</text>
<rect x="346" y="52" width="36" height="42" rx="5" fill="#E4F6F4"/><path d="M364 94C364 118 354 124 354 146" fill="none" stroke="rgba(228,246,244,.75)" stroke-width="1.6"/>
<polygon points="336,146 372,146 384,160 384,226 324,226 324,160" fill="#E4F6F4"/><rect x="334" y="176" width="40" height="40" rx="7" fill="{c["c1"]}" opacity=".5"/></svg>'''

# ----------------------------------------------------------------- division page
def division(k, L):
    t, d, c = T[L], D[k][L], DIV[k]
    i = ORDER.index(k)
    prev_k, next_k = ORDER[i-1], ORDER[(i+1) % 5]
    mail = MAIL[d['mail']]
    facts = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in d['facts'])
    facts += f'<div><dt>{"Kontakt" if L=="sr" else "Contact"}</dt><dd><a href="mailto:{mail}">{mail}</a></dd></div>'
    serv = ''.join(f'<div class="row"><h3 class="h3"><span class="n">{j+1:02d}</span>{e(a)}</h3><p>{e(b)}</p></div>' for j, (a, b) in enumerate(d['serv']))
    extra = ''
    if k == 'io':
        h = HOME[L]
        prods = product_cards(L, h)
        extra += f'''<section class="sec sec--alt"><div class="wrap"><div class="sec-head"><div>{kicker(h["p_k"])}<h2 class="h2">{e(h["p_h"])}</h2></div></div>{prods}</div></section>'''
    if 'ref' in d:
        r = d['ref']
        chips = ', '.join(r['chips'])
        extra += f'''<section class="sec sec--alt"><div class="wrap showcase">
<div>{kicker(r["k"])}<h2 class="h2">{e(r["h"])}</h2>
<div class="partner" style="margin:28px 0 0"><div class="plate" style="max-width:240px;height:84px"><img src="/assets/partners/wjdido.png" alt="WJDIDO" loading="lazy"></div></div>
<p class="small" style="margin:6px 0 14px">{e(r["partner"])}</p><p class="body">{e(r["text"])}</p>
<p class="chips" style="margin-top:16px"><b>{e(chips)}</b></p>
<p style="margin-top:18px"><a class="link" href="https://wjdido.com" target="_blank" rel="noopener">wjdido.com</a></p></div>
<div class="art">{art_visual(c)}</div></div></section>'''
    if 'brand' in d:
        b = d['brand']
        it = b['items']
        extra += f'''<section class="sec sec--alt"><div class="wrap">
<div class="sec-head"><div>{kicker(b["k"])}<h2 class="h2">{e(b["h"])}</h2></div><p class="body">{e(b["text"])}</p></div>
<div class="prods2"><article class="prod2"><div class="art">{art_jar(c, it[0][2])}</div><h3 class="h3">{e(it[0][0])}</h3><p>{e(it[0][1])}</p></article>
<article class="prod2"><div class="art">{art_bottle(c, it[1][2])}</div><h3 class="h3">{e(it[1][0])}</h3><p>{e(it[1][1])}</p></article></div></div></section>'''
    if 'nat' in d:
        n = d['nat']
        extra += f'''<section class="sec sec--alt"><div class="wrap showcase">
<div>{kicker(n["k"])}<h2 class="h2">{e(n["h"])}</h2><p class="body" style="margin-top:22px">{e(n["text"])}</p>
<p class="chips" style="margin-top:18px"><b>{e(", ".join(n["chips"]))}</b></p></div>
<div class="art">{art_tea(c, *n["box"])}</div></div></section>'''
    if 'spaces' in d:
        sp = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in d['spaces'])
        extra += f'''<section class="sec"><div class="wrap"><div class="sec-head"><div>{kicker(d["spaces_k"])}<h2 class="h2">{e(d["spaces_h"])}</h2></div></div><div class="grid4">{sp}</div></div></section>'''
    if 'steps' in d:
        stp = ''.join(f'<div><span class="n">{j+1:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for j, (a, b) in enumerate(d['steps']))
        extra += f'''<section class="sec"><div class="wrap"><div class="sec-head"><div>{kicker(d["steps_k"])}<h2 class="h2">{e(d["steps_h"])}</h2></div></div><div class="grid4">{stp}</div></div></section>'''

    style = f'--accent:{c["acc"]}'
    return head(L, d['title'], d['desc'], k).replace('<body>', f'<body style="{style}">') + header(L, k) + f'''<main id="main">
<section class="dhero"><div class="aura" aria-hidden="true" style="--a1:{c["c1"]};--a2:{c["c2"]};--a3:{c["acc"]};--a4:{c["c1"]}"><i class="a1"></i><i class="a2"></i><i class="a3"></i></div><div class="grid-bg" aria-hidden="true"></div><div class="wrap" style="position:relative">
<p class="crumbs"><a href="{url("home",L)}">DCO Group</a><span aria-hidden="true">/</span><span>{e(d["name"])}</span></p>
<div class="dhero__grid"><div>
<h1 class="display" data-split>{e(d["name"])}</h1>
<p class="tagline" data-after>{e(d["tag"])}</p>
<p class="lede" data-after>{e(d["intro"])}</p>
<div class="btns" data-after><a class="btn" href="mailto:{mail}">{e(t["send"])}</a><a class="btn btn--line" href="{url("home",L)}#divizije">{e(t["all_div"])}</a></div>
</div>
<div class="dhero__art" style="--c1:{c["c1"]};background:radial-gradient(110% 80% at 70% 15%, {c["c1"]}66 0%, transparent 55%),radial-gradient(80% 70% at 0% 100%, {c["acc"]}33 0%, transparent 60%),{c["bg"]}"><span class="ring r1"></span><span class="ring r2"></span><span class="pbig">0{i+1}</span>{mark(c["c1"], c["c2"], label=d["name"])}</div></div>
<p class="dhero__facts"><span>{e(t["st_label"])}<span class="pill" style="--div:{c["acc"]};margin-left:10px">{e(t["status"][d["status"]])}</span></span><span>{"Divizija" if L=="sr" else "Division"}<b>{i+1} / 5</b></span><span>{"Kontakt" if L=="sr" else "Contact"}<b>{mail}</b></span></p>
</div></section>

<section class="sec sec--alt"><div class="wrap split">
<div>{kicker("O diviziji" if L=="sr" else "About the division")}<h2 class="h2" style="margin-bottom:28px">{e(d["about_h"])}</h2>
{"".join(f'<p class="body">{e(p)}</p>' for p in d["about"])}</div>
<div><p class="kicker">{e(t["facts_title"])}</p><dl class="facts">{facts}</dl></div>
</div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><div>{kicker(d["serv_k"])}<h2 class="h2">{e(d["serv_h"])}</h2></div></div>
<div class="rows">{serv}</div></div></section>
{extra}
<section class="sec sec--line"><div class="wrap">{kicker(t["vision"])}<p class="statement" data-read>{e(d["vision"])}</p></div></section>

<section style="padding-bottom:clamp(60px,8vw,110px)"><div class="wrap">
<div class="cta" style="background:{c["bg"]}"><div><h2 class="h2">{e(d["cta"])}</h2><p>{e(t["reply"])}</p></div>
<p><a class="btn" href="mailto:{mail}">{mail}</a></p></div>
<nav class="pn" aria-label="{"Divizije" if L=="sr" else "Divisions"}"><a href="{url(prev_k,L)}"><span>{e(t["prev"])}</span><b>{e(D[prev_k][L]["name"])}</b></a>
<a href="{url(next_k,L)}"><span>{e(t["next"])}</span><b>{e(D[next_k][L]["name"])}</b></a></nav>
</div></section>
</main>
''' + footer(L)

# ----------------------------------------------------------------- contact
def contact(L):
    t, cc, h = T[L], CONTACT[L], HOME[L]
    F = FORM[L]
    mails = ''.join(f'<a href="mailto:{MAIL[m]}"><span class="k">{e(a)}</span><span class="v">{MAIL[m]}</span><span class="d">{e(d)}</span></a>' for a, m, d in h['mails'])
    cities = ''.join(f'<article class="city"><span class="c">{e(a)}</span><h3>{e(b)}</h3><p>{e(cx)}</p></article>' for a, b, cx in cc['cities'])
    ig = ''
    for name, handle, k in IG:
        if k == 'rg':
            av = f'<span class="av" style="background:#F0EFEB">{RG_MARK}</span>'
        elif k:
            av = f'<span class="av" style="background:{DIV[k]["bg"]}">{mark(DIV[k]["c1"], DIV[k]["c2"])}</span>'
        else:
            av = f'<span class="av" style="background:#1D1C2C">{mark()}</span>'
        ig += f'<a href="https://www.instagram.com/{handle}" target="_blank" rel="noopener">{av}<span><b>{e(name)}</b><span>@{handle}</span></span></a>'
    return head(L, cc['title'], cc['desc'], 'contact') + header(L, 'contact') + f'''<main id="main">
<section class="phero"><div class="aura" aria-hidden="true"><i class="a1"></i><i class="a2"></i><i class="a3"></i><i class="a4"></i></div><div class="grid-bg" aria-hidden="true"></div><div class="wrap" style="position:relative">{kicker(t["contact"], "#F4A62A")}<h1 class="display" data-split>{e(cc["h1"])}</h1><p class="lede" data-after>{e(cc["lede"])}</p></div></section>
<section style="padding-bottom:clamp(70px,9vw,130px)"><div class="wrap contact-grid">
<div><div class="mails mails--stack">{mails}</div></div>
<form class="cform" id="cform" novalidate data-ok="{e(F["ok"])}">
<h2 class="h3" style="margin-bottom:6px">{e(F["h"])}</h2><p class="small" style="margin-bottom:22px">{e(F["note"])}</p>
<div class="frow"><label class="field"><span>{e(F["name"])}</span><input name="name" autocomplete="name" required></label>
<label class="field"><span>{e(F["mail"])}</span><input name="email" type="email" autocomplete="email" required></label></div>
<label class="field"><span>{e(F["topic"])}</span><select name="to">{"".join(f'<option value="{MAIL[m]}">{e(a)}</option>' for a, m, _ in h["mails"])}</select></label>
<label class="field"><span>{e(F["msg"])}</span><textarea name="msg" rows="5" required></textarea></label>
<p class="ferr" role="alert" hidden>{e(F["err"])}</p>
<button class="btn" type="submit">{e(F["send"])}{ARROW_SVG}</button><p class="fstatus small" role="status"></p>
</form></div></section>
<section class="sec sec--alt"><div class="wrap"><div class="sec-head"><div>{kicker(cc["seats_k"])}<h2 class="h2">{e(cc["seats_h"])}</h2></div></div><div class="cities">{cities}</div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><div>{kicker(cc["ig_k"])}<h2 class="h2">{e(cc["ig_h"])}</h2></div></div><div class="ig">{ig}</div></div></section>
</main>
''' + footer(L)

PRIV = {
 'sr': dict(title='Politika privatnosti — DCO Group', h1='Politika privatnosti', upd='Poslednja izmena: decembar 2026.',
   secs=[('Ko smo','Sajt dco-group.vercel.app vodi DCO Group, sa sedištima u Beogradu (Srbija) i Doboju (BiH). Za sva pitanja o privatnosti pišite na dcogroup.info@gmail.com.'),
         ('Koje podatke prikupljamo','Sajt ne koristi kolačiće za praćenje ni analitiku i ne traži registraciju. Forma na stranici Kontakt ne šalje podatke na naš server: otvara vaš program za e-poštu sa popunjenom porukom. Podatke vidimo tek kada nam poruku pošaljete.'),
         ('Kako koristimo vaše poruke','Podatke iz poruke koristimo samo da vam odgovorimo i da vodimo dogovor o saradnji. Ne prodajemo ih i ne delimo ih sa trećim licima radi marketinga.'),
         ('Spoljne usluge','Sajt je hostovan na platformi Vercel. Fontovi se učitavaju sa Google Fonts, a biblioteke za animacije sa jsDelivr. Ove usluge tehnički vide vašu IP adresu kada otvorite sajt, prema svojim pravilima privatnosti.'),
         ('Vaša prava','Možete tražiti uvid u podatke koje imamo o vama, njihovu izmenu ili brisanje. Pišite na dcogroup.info@gmail.com i odgovorićemo u najkraćem roku.')]),
 'en': dict(title='Privacy policy — DCO Group', h1='Privacy policy', upd='Last updated: December 2026.',
   secs=[('Who we are','The website dco-group.vercel.app is run by DCO Group, with offices in Belgrade (Serbia) and Doboj (Bosnia and Herzegovina). For any privacy question, write to dcogroup.info@gmail.com.'),
         ('What we collect','The site uses no tracking cookies or analytics and asks for no registration. The form on the Contact page does not send data to our server: it opens your email app with the message filled in. We only see your details once you send us the message.'),
         ('How we use your messages','We use what you send us only to reply and to arrange working together. We do not sell it or share it with third parties for marketing.'),
         ('Outside services','The site is hosted on Vercel. Fonts load from Google Fonts and animation libraries from jsDelivr. These services technically see your IP address when you open the site, under their own privacy policies.'),
         ('Your rights','You can ask to see, correct or delete the data we hold about you. Write to dcogroup.info@gmail.com and we will reply as soon as we can.')]),
}

def privacy(L):
    t, P = T[L], PRIV[L]
    secs = ''.join(f'<section class="legal__sec"><h2 class="h3">{e(a)}</h2><p class="body">{e(b)}</p></section>' for a, b in P['secs'])
    return head(L, P['title'], P['title'], 'privacy') + header(L, 'privacy') + f'''<main id="main">
<section class="phero"><div class="wrap">{kicker(t["legal"], "#F4A62A")}<h1 class="display" data-split>{e(P["h1"])}</h1><p class="small" style="margin-top:18px" data-after>{e(P["upd"])}</p></div></section>
<section style="padding-bottom:clamp(80px,10vw,140px)"><div class="wrap legal">{secs}</div></section></main>
''' + footer(L)

def notfound():
    L = 'sr'
    return head(L, 'Stranica nije pronađena — DCO Group', 'Stranica koju tražite ne postoji.', '404') + header(L, '404') + f'''<main id="main">
<section class="phero" style="min-height:70vh"><div class="wrap">{kicker("404")}
<h1 class="display" data-split>Ova stranica ne postoji.</h1>
<p class="lede" data-after>Adresa je možda pogrešno ukucana ili je stranica premeštena. Page not found.</p>
<div class="btns" style="margin-top:32px" data-after><a class="btn" href="/">Na početnu</a><a class="btn btn--line" href="/en/index.html">English home</a></div>
</div></section></main>
''' + footer(L)

# ----------------------------------------------------------------- write
def write(path, s):
    p = os.path.join(OUT, path.lstrip('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    shutil.copytree(SRC, OUT, dirs_exist_ok=True)
    for L in ('sr', 'en'):
        write(PAGES['home'][0 if L=='sr' else 1], home(L))
        write(PAGES['contact'][0 if L=='sr' else 1], contact(L))
        for k in ORDER:
            write(PAGES[k][0 if L=='sr' else 1], division(k, L))
    write('/404.html', notfound())
    for L in ('sr', 'en'):
        write(PAGES['privacy'][0 if L=='sr' else 1], privacy(L))
    base = 'https://dco-group.vercel.app'
    urls = ''.join(f'<url><loc>{base}{url(k, L)}</loc></url>' for k in PAGES for L in ('sr', 'en'))
    write('/sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    write('/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n')
    n = sum(len(f) for _, _, f in os.walk(OUT))
    print('built', n, 'files')
