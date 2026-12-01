# -*- coding: utf-8 -*-
# Gera as paginas HTML estaticas do site NDZ. Uso: python3 _build/build.py  (na raiz do projeto)
import os, json
BASE = "https://ndz-estudio-fitness.pages.dev"
WA = "554599271282"; WA_TXT = "+55 45 9927-1282"
EMAIL = "contato@estudiondz.com.br"
IG = "https://www.instagram.com/ndzestudio/"
FB = "https://www.facebook.com/profile.php?id=100091975865241"
END = "Av. General Meira, 755 - Yolanda, Foz do Iguaçu - PR, 85863-110"
MAPS = "https://www.google.com/maps/place/NDZ+Exclusive+Training+-+Est%C3%BAdio+Fitness/@-25.5546204,-54.5825419,17z"
MARK = open("assets/img/mark.svg").read().replace('<svg ','<svg aria-hidden="true" ')
ICO = {
 "wa":'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 14.9L2 22l5.25-1.38A9.9 9.9 0 1 0 12.04 2zm0 1.8a8.1 8.1 0 1 1-4.2 15.04l-.3-.18-3.1.82.83-3.02-.2-.31A8.1 8.1 0 0 1 12.04 3.8zm-3.2 3.9c-.2 0-.5.07-.76.35-.26.28-1 .98-1 2.4s1.03 2.8 1.17 3c.14.2 2 3.2 4.95 4.36 2.45.96 2.95.77 3.48.72.53-.05 1.7-.7 1.94-1.37.24-.68.24-1.26.17-1.38-.07-.12-.26-.2-.55-.34-.29-.15-1.7-.84-1.97-.94-.26-.1-.46-.14-.65.15-.2.29-.75.94-.92 1.13-.17.2-.34.22-.63.07-.29-.14-1.22-.45-2.32-1.43-.86-.76-1.44-1.7-1.6-1.99-.17-.29-.02-.45.13-.6.13-.13.29-.34.43-.5.14-.17.2-.29.29-.48.1-.2.05-.36-.02-.5-.07-.15-.65-1.6-.9-2.18-.23-.56-.47-.49-.65-.5h-.55z"/></svg>',
 "pin":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "mail":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "ig":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "user":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
 "dumb":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.5 6.5v11M17.5 6.5v11M3.5 9v6M20.5 9v6M6.5 12h11"/></svg>',
 "bolt":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
 "fist":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 11V6a2 2 0 0 1 4 0v4m0 0V5a2 2 0 0 1 4 0v5m0 0V7a2 2 0 0 1 4 0v8a7 7 0 0 1-7 7h-1a6 6 0 0 1-6-6v-3a2 2 0 0 1 4 0"/></svg>',
 "heart":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 22l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/></svg>',
 "star":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 2 3 6.3 7 .9-5 4.8 1.3 6.9L12 17.6 5.7 21l1.3-6.9-5-4.8 7-.9z"/></svg>',
 "target":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1" fill="currentColor"/></svg>',
}
NAV = [("/","Início"),("/sobre/","O Estúdio"),("/modalidades/","Modalidades"),("/planos/","Planos"),("/contato/","Contato")]

def photo(name, alt, eager=False):
    attrs = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<div class="ph"><img src="/assets/img/fotos/{name}" alt="{alt}" width="800" height="1000" {attrs}></div>'

def schema(extra=""):
    d = {"@context":"https://schema.org","@type":["ExerciseGym","HealthClub"],"@id":BASE+"/#estudio","name":"NDZ Exclusive Training - Estúdio Fitness","alternateName":"NDZ Studio","url":BASE+"/","logo":BASE+"/assets/img/mark.svg","image":BASE+"/assets/img/og-image.png","telephone":"+"+WA,"email":EMAIL,
     "description":"Estúdio fitness exclusivo em Foz do Iguaçu com personal incluso nos planos: treino funcional, musculação e personal fight.",
     "address":{"@type":"PostalAddress","streetAddress":"Av. General Meira, 755","addressNeighborhood":"Yolanda","addressLocality":"Foz do Iguaçu","addressRegion":"PR","postalCode":"85863-110","addressCountry":"BR"},
     "geo":{"@type":"GeoCoordinates","latitude":-25.5546204,"longitude":-54.579967},"hasMap":MAPS,"sameAs":[IG,FB],"areaServed":"Foz do Iguaçu, PR"}
    return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'+extra

def page(path, title, desc, body, current=None, h1_schema="", ogimg="/assets/img/og-image.png", robots="index, follow", outfile=None):
    url = BASE + path
    cur = ' aria-current="page"'
    nav = "".join('<a href="%s"%s>%s</a>' % (h, cur if h==current else "", t) for h,t in NAV)
    html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}, max-image-preview:large">
<meta name="theme-color" content="#07090b">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="NDZ Exclusive Training">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{ogimg}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/assets/img/favicon.svg">
<link rel="stylesheet" href="/assets/css/styles.css">
{h1_schema}
</head>
<body>
<a class="skip" href="#main">Ir para o conteúdo</a>
<header class="hdr"><div class="wrap">
<a class="brand" href="/" aria-label="NDZ Exclusive Training - página inicial">{MARK}<span>NDZ<small>Exclusive Training</small></span></a>
<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Abrir menu"><span></span></button>
<nav class="nav" id="nav" aria-label="Principal">{nav}<a class="btn btn-primary" data-wa href="https://wa.me/{WA}">Aula experimental</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="ftr"><div class="wrap">
<div class="ftr-grid">
<div><a class="brand" href="/">{MARK}<span>NDZ<small>Exclusive Training</small></span></a><p style="margin-top:18px">Estúdio fitness exclusivo em Foz do Iguaçu. Personal incluso em todos os planos.</p></div>
<div><h4>Navegação</h4><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
<div><h4>Legal</h4><ul><li><a href="/politica-de-privacidade/">Política de Privacidade</a></li><li><a href="/termos-de-uso/">Termos de Uso</a></li></ul></div>
<div><h4>Contato</h4><ul><li><a href="https://wa.me/{WA}" data-wa>WhatsApp {WA_TXT}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{IG}" target="_blank" rel="noopener">@ndzestudio</a></li><li><a href="{MAPS}" target="_blank" rel="noopener">{END}</a></li></ul></div>
</div>
<div class="ftr-bot"><span>© <span id="ano">2026</span> NDZ Exclusive Training. Todos os direitos reservados.</span><span><a href="https://ldtnegociosesolucoes.com" target="_blank" rel="noopener">Site por LDT Negócios &amp; Soluções</a></span></div>
</div></footer>
<a class="wa" data-wa href="https://wa.me/{WA}" aria-label="Falar no WhatsApp">{ICO["wa"]}</a>
<script src="/assets/js/config.js"></script>
<script src="/assets/js/main.js" defer></script>
</body>
</html>'''
    folder = path.strip("/")
    out = os.path.join(folder,"index.html") if folder else "index.html"
    if outfile: out = outfile
    elif folder: os.makedirs(folder, exist_ok=True)
    open(out,"w",encoding="utf-8").write(html)

def phero(crumb, h1, lead):
    return f'<section class="phero"><div class="wrap"><div class="crumbs"><a href="/">Início</a> / {crumb}</div><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'

def equipe(h2='Quem treina você', intro=True):
    T=[("Nicolas Diaz","Fundador e proprietário","nicolas-v3.webp","Nicolas Diaz, fundador do NDZ Exclusive Training",""),
       ("Willian","Personal trainer","willian-v2.webp","Willian, personal trainer da equipe NDZ","Profissional de Educação Física desde 2007, especialista em hipertrofia e emagrecimento, com 15 anos de experiência em treinamento resistido."),
       ("João","Professor de Educação Física","joao-v4.jpg","Professor João, equipe NDZ","Graduado em Educação Física, pós-graduado em Fisiologia do Esporte, Treinamento e Performance. Instrutor de Muay Thai."),
       ("Katiane","Professora de Educação Física","katiane-v2.webp","Professora Katiane, equipe NDZ","Especialista em treinamento feminino e emagrecimento sustentável, com certificações em treinamento funcional e avaliação física."),
       ("Henrique","Professor de Educação Física","henrique-v2.webp","Professor Henrique, equipe NDZ","Acadêmico de Educação Física, com experiência em treinamento funcional e resistido.")]
    cards=""
    for n,r,f,alt,b in T:
        img=(f'<img src="/assets/img/equipe/{f}" alt="{alt}" width="128" height="128" loading="lazy">' if f else f'<span class="ini" aria-hidden="true">{n[0]}</span>')
        bio=f'<p>{b}</p>' if b else ''
        cards+=f'<div class="card team rv"><div class="avatar">{img}</div><h3>{n}</h3><span class="role">{r}</span>{bio}</div>'
    return f'<section style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="head rv"><span class="eyebrow">Equipe</span><h2>{h2}</h2></div><div class="grid team-grid">{cards}</div></div></section>\n'

def band(t="Agende sua aula experimental", p="Venha conhecer o estúdio, conversar com o treinador e sentir como é ter um treino feito para você."):
    return f'<section><div class="wrap"><div class="band rv"><h2>{t}</h2><p>{p}</p><a class="btn btn-primary" data-wa href="https://wa.me/{WA}">{ICO["wa"]} Chamar no WhatsApp</a></div></div></section>'

FAQ = [
 ("O personal está mesmo incluso no plano?","Sim. No NDZ, o acompanhamento de personal faz parte dos planos, sem cobrança separada por isso. Fale com a recepção no WhatsApp para saber os valores e condições atuais."),
 ("Preciso ter experiência para começar?","Não. O estúdio atende do iniciante ao atleta, e o treino é montado de acordo com o seu nível, objetivo e rotina."),
 ("Como funciona a aula experimental?","Você agenda pelo WhatsApp, visita o estúdio e faz um treino para conhecer o ambiente e a metodologia, sem compromisso."),
 ("Quais modalidades o estúdio oferece?","Treino funcional, musculação e personal fight, além de turmas específicas para o público 60+ e Kids. Consulte a disponibilidade de horários com a recepção."),
 ("Onde fica o NDZ?","Na Avenida General Meira, 755, bairro Yolanda, em Foz do Iguaçu - PR."),
]
def faq():
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    return f'<div class="faq rv">{items}</div><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'

MODS = [
 ("01","Musculação","dumb","musculacao.jpg","Treino de força com acompanhamento de personal em todas as etapas: técnica, progressão de carga e foco no seu objetivo.",["Estética, força e saúde","Execução orientada","Do iniciante ao avançado"]),
 ("02","Treino Funcional","bolt","funcional.jpg","Movimentos naturais, circuitos dinâmicos e condicionamento para ganhar disposição, mobilidade e resistência no dia a dia.",["Condicionamento físico","Mobilidade e coordenação","Aulas dinâmicas"]),
 ("03","Personal Fight","fist","fight.jpg","Treino inspirado nas lutas, com personal: técnica, ritmo, queima calórica e confiança, sem precisar de experiência prévia.",["Cardio intenso","Coordenação e postura","Alívio do estresse"]),
 ("04","Treino 60+","heart","60mais.jpg","Atividade física segura e adaptada para quem busca qualidade de vida, autonomia, equilíbrio e longevidade.",["Força e equilíbrio","Respeito ao ritmo","Acompanhamento próximo"]),
 ("05","Kids","star","kids.jpg","Movimento, coordenação e diversão para as crianças criarem o hábito saudável desde cedo, em ambiente orientado.",["Coordenação motora","Disciplina e diversão","Ambiente seguro"]),
]
def mod_cards(n=5):
    out = ""
    for num,t,ic,img,d,lst in MODS[:n]:
        li = "".join(f"<li>{x}</li>" for x in lst)
        out += f'<article class="card mod rv"><div class="body"><span class="num">{num}</span><h3>{t}</h3><p>{d}</p><ul class="chk">{li}</ul></div></article>'
    return out

# ---------------- HOME ----------------
home = f'''
<section class="hero"><div class="hero-bg"><img src="/assets/img/fotos/hero-v2.webp" alt="" width="1600" height="900" fetchpriority="high"></div>
<div class="wrap hero-grid"><div>
<span class="eyebrow">Estúdio fitness exclusivo · Foz do Iguaçu</span>
<h1>Seu treino é <span class="stroke">único.</span><br>Do iniciante ao <span class="hl">atleta.</span></h1>
<p class="lead">Cansado das academias convencionais? No NDZ você treina com personal incluso, em um estúdio pensado para resultado, atenção e exclusividade.</p>
<div class="cta"><a class="btn btn-primary" data-wa href="https://wa.me/{WA}">{ICO["wa"]} Agendar aula experimental</a><a class="btn btn-ghost" href="/modalidades/">Ver modalidades</a></div>
<div class="hero-pills"><span class="pill">Personal incluso</span><span class="pill">Treino funcional</span><span class="pill">Musculação</span><span class="pill">Personal fight</span></div>
</div>
<div class="hero-art rv"><div class="ph" style="position:absolute;inset:0"><img src="/assets/img/fotos/hero-card-v2.webp" alt="Nicolas Diaz, fundador do NDZ Exclusive Training, em Foz do Iguaçu" width="288" height="283"></div>
<div class="floating">Personal<br>incluso</div>
<div class="tag"><b>4</b><span>anos de<br>estúdio</span></div></div>
</div></section>
<div class="marquee" aria-hidden="true"><div class="marquee-track"><span>Treino funcional</span><span>Musculação</span><span>Personal fight</span><span>Treino 60+</span><span>Kids</span><span>Resultado</span><span>Treino funcional</span><span>Musculação</span><span>Personal fight</span><span>Treino 60+</span><span>Kids</span><span>Resultado</span></div></div>
<section><div class="wrap"><div class="head rv"><span class="eyebrow">Por que o NDZ</span><h2>Um estúdio feito para <span class="hl">você</span>, não para a multidão</h2><p class="lead">Menos fila, mais atenção. Cada aluno tem um plano de treino pensado para o seu objetivo e acompanhado de perto.</p></div>
<div class="grid g3">
<div class="card rv"><div class="ico">{ICO["user"]}</div><h3>Personal incluso</h3><p>O acompanhamento individual faz parte dos nossos planos. Você não treina sozinho.</p></div>
<div class="card rv"><div class="ico">{ICO["target"]}</div><h3>Treino sob medida</h3><p>Do iniciante ao atleta: o plano respeita o seu nível, a sua rotina e a sua meta.</p></div>
<div class="card rv"><div class="ico">{ICO["star"]}</div><h3>Ambiente exclusivo</h3><p>Espaço reservado, atmosfera motivadora e atendimento próximo, longe das academias convencionais.</p></div>
</div></div></section>
<section style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="head rv"><span class="eyebrow">Modalidades</span><h2>Escolha como você quer <span class="hl">evoluir</span></h2></div>
<div class="grid g3">{mod_cards(3)}</div>
<p style="text-align:center;margin-top:40px"><a class="btn btn-ghost" href="/modalidades/">Ver todas, incluindo 60+ e Kids</a></p></div></section>
<section><div class="wrap split solo">
<div class="rv"><span class="eyebrow">O estúdio</span><h2>Treino com <span class="hl">método</span>, proximidade e resultado</h2>
<p class="lead">Há 4 anos o NDZ Exclusive Training transforma a rotina de quem quer treinar com acompanhamento de verdade em Foz do Iguaçu.</p>
<ul class="chk"><li>Acompanhamento de personal em todos os planos</li><li>Turmas para adultos, 60+ e crianças</li><li>Treino funcional, musculação e fight no mesmo lugar</li></ul>
<p style="margin-top:28px"><a class="btn btn-primary" href="/sobre/">Conheça o estúdio</a></p></div></div></section>
<section style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="head rv"><span class="eyebrow">Como começar</span><h2>Do primeiro contato ao primeiro treino</h2></div>
<div class="steps"><div class="step rv"><h3>Chame no WhatsApp</h3><p>Fale com a recepção e conte seu objetivo.</p></div><div class="step rv"><h3>Agende a experimental</h3><p>Escolha um horário e venha conhecer o estúdio.</p></div><div class="step rv"><h3>Treine com personal</h3><p>Sinta na prática a metodologia NDZ.</p></div><div class="step rv"><h3>Evolua com plano</h3><p>Escolha o plano ideal e siga com acompanhamento.</p></div></div></div></section>
<section style="background:var(--bg-2);border-top:1px solid var(--line)"><div class="wrap" style="max-width:900px"><div class="head rv"><span class="eyebrow">Dúvidas frequentes</span><h2>Perguntas e respostas</h2></div>{faq()}</div></section>
{equipe()}
{band()}'''
page("/","NDZ Exclusive Training | Estúdio Fitness com Personal em Foz do Iguaçu - PR","Estúdio fitness exclusivo em Foz do Iguaçu com personal incluso: treino funcional, musculação e personal fight. Agende sua aula experimental.",home,"/",schema())

# ---------------- SOBRE ----------------
sobre = phero("O Estúdio","Exclusividade que você <span class=\"hl\">sente</span> no treino","Conheça o NDZ Exclusive Training, o estúdio fitness de Foz do Iguaçu criado para quem quer atenção, método e resultado.") + f'''
<section><div class="wrap split solo">
<div class="rv"><span class="eyebrow">Nossa história</span><h2>Mais de 4 anos transformando rotinas</h2>
<p>O NDZ Exclusive Training nasceu da vontade de oferecer uma alternativa às academias convencionais: um estúdio onde cada aluno é conhecido pelo nome, tem seu treino planejado e conta com um profissional ao lado.</p>
<p>Sob a condução do treinador Nicolas Diaz, o estúdio reúne treino funcional, musculação e personal fight, com turmas para diferentes idades e objetivos, do iniciante ao atleta.</p>
<div class="stats"><div class="stat"><b>4</b><span>anos de estúdio</span></div><div class="stat"><b>5</b><span>modalidades</span></div><div class="stat"><b>100%</b><span>com personal</span></div></div></div></div></section>
<section style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="head rv"><span class="eyebrow">Nossos pilares</span><h2>O que guia cada aula</h2></div>
<div class="grid g3"><div class="card rv"><div class="ico">{ICO["user"]}</div><h3>Atenção individual</h3><p>Seu treino é único. Acompanhamos técnica, evolução e objetivos de perto.</p></div><div class="card rv"><div class="ico">{ICO["target"]}</div><h3>Foco em resultado</h3><p>Planejamento e constância para transformar esforço em evolução real.</p></div><div class="card rv"><div class="ico">{ICO["heart"]}</div><h3>Acolhimento</h3><p>Um ambiente em que iniciantes, atletas, crianças e idosos se sentem em casa.</p></div></div></div></section>
{equipe()}
{band()}'''
page("/sobre/","Sobre o NDZ Exclusive Training | Estúdio Fitness em Foz do Iguaçu","Conheça o NDZ Exclusive Training: estúdio fitness exclusivo em Foz do Iguaçu com treino funcional, musculação, personal fight e personal incluso.",sobre,"/sobre/",schema())

# ---------------- MODALIDADES ----------------
mods = phero("Modalidades","Treinos para cada <span class=\"hl\">objetivo</span>","Musculação, funcional, personal fight, 60+ e Kids: escolha o caminho e conte com personal em cada etapa.") + f'''
<section><div class="wrap"><div class="grid g3">{mod_cards(5)}
<article class="card rv" style="display:flex;flex-direction:column;justify-content:center"><span class="eyebrow">Resultado</span><h3>Não sabe por onde começar?</h3><p>Conte seu objetivo à recepção e indicamos o melhor caminho para você.</p><p style="margin-top:20px"><a class="btn btn-primary" data-wa="Olá! Quero ajuda para escolher a melhor modalidade no NDZ." href="https://wa.me/{WA}">Falar com a recepção</a></p></article></div></div></section>
{band("Pronto para treinar do seu jeito?")}'''
page("/modalidades/","Modalidades | Musculação, Funcional, Fight, 60+ e Kids - NDZ Foz do Iguaçu","Musculação, treino funcional, personal fight, treino 60+ e Kids em Foz do Iguaçu. Personal incluso nos planos. Agende sua aula experimental no NDZ.",mods,"/modalidades/",schema())

# ---------------- PLANOS ----------------
planos = phero("Planos","Personal incluso. <span class=\"hl\">Sem pegadinha.</span>","Planos pensados para quem quer treinar com acompanhamento. Consulte valores e condições atualizados direto com a recepção.") + f'''
<section><div class="wrap"><div class="grid g3">
<div class="card plan rv"><div class="ico">{ICO["dumb"]}</div><h3>Musculação</h3><p>Treino de força com personal, plano individual e acompanhamento da evolução.</p><ul class="chk"><li>Personal incluso</li><li>Treino individualizado</li></ul><p style="margin-top:24px"><a class="btn btn-ghost" data-wa="Olá! Quero saber os valores do plano de Musculação no NDZ." href="https://wa.me/{WA}">Consultar valores</a></p></div>
<div class="card plan feat rv"><span class="badge">Aula experimental</span><div class="ico">{ICO["bolt"]}</div><h3>Funcional + Fight</h3><p>Aulas dinâmicas de condicionamento e personal fight, com atenção individual.</p><ul class="chk"><li>Personal incluso</li><li>Turmas dinâmicas</li><li>Do iniciante ao atleta</li></ul><p style="margin-top:24px"><a class="btn btn-primary" data-wa href="https://wa.me/{WA}">Agendar experimental</a></p></div>
<div class="card plan rv"><div class="ico">{ICO["heart"]}</div><h3>60+ e Kids</h3><p>Turmas específicas para a terceira idade e para crianças, em ambiente seguro e acolhedor.</p><ul class="chk"><li>Acompanhamento próximo</li><li>Treino adaptado</li></ul><p style="margin-top:24px"><a class="btn btn-ghost" data-wa="Olá! Quero saber os valores das turmas 60+ e Kids no NDZ." href="https://wa.me/{WA}">Consultar valores</a></p></div>
</div></div></section>
<section style="background:var(--bg-2);border-block:1px solid var(--line)"><div class="wrap"><div class="head rv"><span class="eyebrow">Como funciona</span><h2>Seu primeiro passo é uma conversa</h2></div>
<div class="steps"><div class="step rv"><h3>Contato</h3><p>Chame a recepção no WhatsApp.</p></div><div class="step rv"><h3>Experimental</h3><p>Agende e conheça o estúdio.</p></div><div class="step rv"><h3>Plano</h3><p>Receba as opções e escolha a ideal.</p></div><div class="step rv"><h3>Treino</h3><p>Comece com personal ao seu lado.</p></div></div></div></section>
<section><div class="wrap" style="max-width:900px"><div class="head rv"><span class="eyebrow">Dúvidas</span><h2>Perguntas frequentes</h2></div>{faq()}</div></section>
{band()}'''
page("/planos/","Planos com Personal Incluso | NDZ Exclusive Training - Foz do Iguaçu","Planos de musculação, funcional, fight, 60+ e Kids com personal incluso em Foz do Iguaçu. Consulte valores e agende sua aula experimental.",planos,"/planos/",schema())

# ---------------- CONTATO ----------------
contato = phero("Contato","Vamos <span class=\"hl\">conversar?</span>","Agende sua aula experimental ou tire suas dúvidas. Respondemos pelo WhatsApp.") + f'''
<section style="padding-top:20px"><div class="wrap"><div class="contact">
<div class="rv"><h2 style="font-size:2rem">Fale com o NDZ</h2>
<div class="info">
<a href="https://wa.me/{WA}" data-wa>{ICO["wa"]}<span><b>WhatsApp · Recepção NDZ</b>{WA_TXT}</span></a>
<a href="mailto:{EMAIL}">{ICO["mail"]}<span><b>E-mail</b>{EMAIL}</span></a>
<a href="{IG}" target="_blank" rel="noopener">{ICO["ig"]}<span><b>Instagram</b>@ndzestudio</span></a>
<a href="{MAPS}" target="_blank" rel="noopener">{ICO["pin"]}<span><b>Endereço</b>{END}</span></a>
</div><p>Horários de funcionamento: confirme com a recepção pelo WhatsApp.</p></div>
<div class="card rv"><h3>Solicite sua aula experimental</h3><p>Preencha e continue a conversa no WhatsApp.</p>
<form id="form-contato" novalidate>
<div class="f"><label for="nome">Nome</label><input id="nome" name="nome" autocomplete="name" required><span class="err" id="err-nome" role="alert"></span></div>
<div class="f"><label for="telefone">WhatsApp</label><input id="telefone" name="telefone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(45) 99999-9999" required><span class="err" id="err-telefone" role="alert"></span></div>
<div class="f"><label for="interesse">Interesse</label><select id="interesse" name="interesse" required><option value="">Selecione</option><option>Musculação</option><option>Treino funcional</option><option>Personal fight</option><option>Treino 60+</option><option>Kids</option><option>Ainda não sei</option></select><span class="err" id="err-interesse" role="alert"></span></div>
<div class="f"><label for="mensagem">Mensagem (opcional)</label><textarea id="mensagem" name="mensagem"></textarea></div>
<button class="btn btn-primary" type="submit">{ICO["wa"]} Enviar pelo WhatsApp</button>
<p id="form-ok" hidden role="status" style="color:var(--green);margin:0">Abrimos o WhatsApp com sua mensagem. É só enviar!</p>
</form></div></div>
<div class="map rv"><iframe title="Mapa do NDZ Exclusive Training em Foz do Iguaçu" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=-25.5546204,-54.579967&hl=pt-BR&z=17&output=embed"></iframe></div>
</div></section>'''
page("/contato/","Contato e Localização | NDZ Exclusive Training - Foz do Iguaçu","Fale com o NDZ Exclusive Training pelo WhatsApp +55 45 9927-1282. Av. General Meira, 755, Foz do Iguaçu - PR. Agende sua aula experimental.",contato,"/contato/",schema())

# ---------------- LEGAIS ----------------
priv = phero("Política de Privacidade","Política de Privacidade","Como o NDZ Exclusive Training trata os dados pessoais, conforme a Lei Geral de Proteção de Dados (LGPD, Lei nº 13.709/2018).") + f'''
<section style="padding-top:20px"><div class="wrap legal">
<p>Última atualização: dezembro de 2026.</p>
<h2>1. Quem somos</h2><p>NDZ Exclusive Training (estúdio fitness), localizado na {END}. Contato para assuntos de privacidade: <a class="hl" href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. Dados que coletamos</h2><ul><li>Dados informados voluntariamente no formulário de contato: nome, telefone/WhatsApp, interesse e mensagem.</li><li>Dados de contato enviados diretamente por WhatsApp, e-mail ou redes sociais.</li></ul>
<p>Este site não utiliza cookies de rastreamento ou publicidade por padrão. Se ferramentas de análise forem ativadas no futuro, esta política e o aviso de cookies serão atualizados.</p>
<h2>3. Como o formulário funciona</h2><p>Ao enviar o formulário, os dados são usados apenas para abrir uma conversa no WhatsApp com o estúdio. O site não armazena essas informações em banco de dados próprio.</p>
<h2>4. Finalidades e base legal</h2><p>Usamos os dados para responder solicitações, agendar aulas experimentais e prestar informações sobre os serviços, com base no seu consentimento e na execução de procedimentos preliminares a contrato (art. 7º, I e V, da LGPD).</p>
<h2>5. Compartilhamento</h2><p>Não vendemos dados pessoais. O contato por WhatsApp e o mapa incorporado do Google Maps são serviços de terceiros, sujeitos às políticas de privacidade de seus provedores.</p>
<h2>6. Seus direitos</h2><p>Você pode solicitar confirmação de tratamento, acesso, correção, anonimização, portabilidade, eliminação dos dados e revogação do consentimento, pelo e-mail acima.</p>
<h2>7. Segurança e retenção</h2><p>Adotamos medidas razoáveis para proteger as informações e as mantemos apenas pelo tempo necessário para atender às finalidades descritas ou obrigações legais.</p>
<h2>8. Alterações</h2><p>Esta política pode ser atualizada. A data da última revisão estará sempre indicada nesta página.</p>
</div></section>'''
page("/politica-de-privacidade/","Política de Privacidade | NDZ Exclusive Training","Política de Privacidade do NDZ Exclusive Training: como tratamos dados pessoais conforme a LGPD.",priv,None,schema(),robots="index, follow")

termos = phero("Termos de Uso","Termos de Uso","Condições para utilização do site do NDZ Exclusive Training.") + f'''
<section style="padding-top:20px"><div class="wrap legal">
<p>Última atualização: dezembro de 2026.</p>
<h2>1. Aceitação</h2><p>Ao acessar este site, você concorda com estes Termos de Uso. Se não concordar, recomendamos não utilizá-lo.</p>
<h2>2. Finalidade do site</h2><p>O site apresenta o NDZ Exclusive Training, suas modalidades e canais de contato. As informações têm caráter informativo e podem ser alteradas sem aviso prévio.</p>
<h2>3. Planos, valores e horários</h2><p>Valores, condições, horários e disponibilidade de turmas são informados pela recepção e podem mudar. A contratação de serviços ocorre diretamente com o estúdio, em contrato ou termo próprio.</p>
<h2>4. Saúde e atividade física</h2><p>O conteúdo do site não substitui avaliação médica. Antes de iniciar qualquer atividade física, consulte um profissional de saúde, especialmente se tiver condições preexistentes.</p>
<h2>5. Propriedade intelectual</h2><p>Marcas, logotipos, textos, imagens e demais conteúdos pertencem ao NDZ Exclusive Training ou são usados com autorização, sendo vedada reprodução sem permissão.</p>
<h2>6. Uso adequado</h2><p>É proibido utilizar o site para fins ilícitos, tentar comprometer sua segurança ou enviar informações falsas nos formulários.</p>
<h2>7. Links de terceiros</h2><p>O site pode conter links para WhatsApp, Instagram, Facebook e Google Maps. Não nos responsabilizamos pelo conteúdo ou práticas desses serviços.</p>
<h2>8. Privacidade</h2><p>O tratamento de dados é descrito na <a class="hl" href="/politica-de-privacidade/">Política de Privacidade</a>.</p>
<h2>9. Foro e contato</h2><p>Fica eleito o foro da comarca de Foz do Iguaçu - PR. Dúvidas: <a class="hl" href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>'''
page("/termos-de-uso/","Termos de Uso | NDZ Exclusive Training","Termos de Uso do site do NDZ Exclusive Training, estúdio fitness em Foz do Iguaçu - PR.",termos,None,schema())

# ---------------- 404 ----------------
nf = '<section class="phero" style="min-height:80vh;display:flex;align-items:center"><div class="wrap"><span class="eyebrow">Erro 404</span><h1>Página <span class="hl">não encontrada</span></h1><p class="lead">O endereço que você tentou acessar não existe ou foi movido.</p><a class="btn btn-primary" href="/">Voltar ao início</a></div></section>'
page("/404/","Página não encontrada | NDZ Exclusive Training","Página não encontrada.",nf,None,"",robots="noindex, follow",outfile="404.html")

# sitemap / robots
urls = ["/","/sobre/","/modalidades/","/planos/","/contato/","/politica-de-privacidade/","/termos-de-uso/"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{BASE}{u}</loc></url>\n" for u in urls)+'</urlset>\n'
open("sitemap.xml","w").write(sm)
open("robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("ok")
