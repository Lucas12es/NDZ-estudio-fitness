# NDZ Exclusive Training — Site Institucional

Site institucional premium do **NDZ Exclusive Training** (estúdio fitness, Foz do Iguaçu - PR), desenvolvido pela **LDT Negócios & Soluções** seguindo o Framework LDT.

- **Tipo:** Site Institucional — 5 páginas comerciais + 2 páginas legais (+ 404)
- **Stack:** HTML5, CSS3 e JavaScript puro (sem frameworks, sem build, sem Node.js)
- **Hospedagem alvo:** Cloudflare Pages (publicar a raiz da pasta; comando de build vazio)

## Páginas
| Rota | Conteúdo |
| --- | --- |
| `/` | Início: hero, diferenciais, modalidades, o estúdio, como começar, galeria, FAQ, CTA |
| `/sobre/` | História, pilares e galeria |
| `/modalidades/` | Musculação, Funcional, Personal Fight, 60+ e Kids |
| `/planos/` | Estrutura dos planos (valores via WhatsApp), como funciona, FAQ |
| `/contato/` | WhatsApp, e-mail, Instagram, endereço, formulário (envia por WhatsApp) e mapa |
| `/politica-de-privacidade/` | Página legal (LGPD) |
| `/termos-de-uso/` | Página legal |

## Como executar localmente
Abra `index.html` no navegador, ou sirva a pasta (links usam caminhos absolutos a partir da raiz):
```
python -m http.server 8080
```

## Onde editar
- `assets/js/config.js`: WhatsApp, e-mail, redes, endereço e mensagem padrão.
- `_build/build.py`: gera todas as páginas HTML. Edite os textos e rode `python _build/build.py` na raiz do projeto. Também é possível editar os `.html` diretamente.
- `assets/css/styles.css`: design system (cores, tipografia, componentes).

## Fotos
Coloque as fotos em `assets/img/fotos/` com estes nomes (JPG ou WebP otimizado; ao usar WebP, ajuste a extensão em `_build/build.py`):
Fotos salvas em `assets/img/fotos/`: `hero.webp` (fundo, derivado da foto do card), `hero-card.webp`, `sobre.webp`. Fotos de modalidades (`musculacao.jpg`, `funcional.jpg`, `fight.jpg`, `60mais.jpg`, `kids.jpg`) ainda não existem: o site usa a marca como fallback até serem adicionadas.
Enquanto uma foto não existir, o site exibe automaticamente a marca do estúdio no lugar.

## SEO
Title e description por página, canonical, Open Graph, Twitter Card, `sitemap.xml`, `robots.txt`, Schema.org (`ExerciseGym`/`HealthClub` com endereço e coordenadas, `FAQPage`). A URL base usada é `https://ndz-estudio-fitness.pages.dev`; ao ligar um domínio próprio, altere `BASE` em `_build/build.py`, rode o build e atualize `robots.txt` e `sitemap.xml`.

## Deploy
Duplo clique em `deploy.bat`: envia a pasta ao repositório `https://github.com/Lucas12es/NDZ-estudio-fitness.git` (branch `main`). No Cloudflare Pages: conecte o repositório, **sem comando de build** e diretório de saída `/` (raiz).

## Pendências / dados a confirmar com o cliente
- Horários de funcionamento e valores dos planos (o site direciona para o WhatsApp; nada foi inventado).
- Endereço: o Instagram informa nº 751 e o Google Maps/Facebook, nº 755. O site usa **755**.
- O domínio `ndzestudio.me` (link da bio) está expirado.
- Google Analytics, Search Console e domínio próprio dependem de acesso do cliente.
