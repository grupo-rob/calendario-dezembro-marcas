import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = open(os.path.join(HERE, 'head.html')).read()

def kpi(v, l, s=''):
    return f'<div class="kpi"><b>{v}</b><span>{l}</span>' + (f'<small>{s}</small>' if s else '') + '</div>'
def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def rc(cls, name, kpis, mini, pts, link):
    a = f'<a href="{link}" target="_blank" rel="noopener">relatório completo →</a>' if link else ''
    return (f'<article class="rc {cls}"><header><h3>{name}</h3>{a}</header><div class="kpis">{kpis}</div>'
            + (f'<div class="mini">{mini}</div>' if mini else '')
            + f'<div class="pts"><div class="k">De olho</div>{ul(pts)}</div></article>')

OLV = "Øliver's"

# ---------- tráfego 07 a 13/12 ----------
T_OLV = rc('r-olv', OLV + ' · rede',
  kpi('R$ 4.618,81', 'investido · Meta da rede', '+2,0% contra a semana anterior · Google parado desde 24/10')
  + kpi('136', 'reservas no TagMe', '1.211 pessoas · 64 vieram do Meta')
  + kpi('R$ 33,75', 'por reserva do Meta', '−18,6% contra a semana anterior')
  + kpi('49', 'pedidos de delivery pelo Meta', 'eram 88 · R$ 4.777,20 no Pixel'),
  '<div><b>Salão</b><br>R$ 1.882,92 → 60 reservas, 549 pessoas · R$ 31,38 por reserva</div>'
  '<div><b>Delivery</b><br>R$ 1.176,66 → 23 pedidos, R$ 51,16 cada</div>'
  '<div><b>Copacabana</b> · conta do franqueado · <a href="https://report.ghostlab7.com.br/olivers-copacabana/2026-12-13/" target="_blank" rel="noopener">report</a><br>R$ 1.153,15 → 14 pedidos, R$ 1.329,60 no Pixel · R$ 82,37 por pedido · eram 12</div>'
  '<div><b>Lapa</b> · conta do franqueado · <a href="https://report.ghostlab7.com.br/olivers-lapa/2026-12-13/" target="_blank" rel="noopener">report</a><br>R$ 391,57 → 22 pedidos, R$ 2.617,00 no Pixel · R$ 17,80 por pedido · eram 16 · 60 cadastros</div>',
  ['O salão segue sendo o canal que mais devolve: reserva mais barata com a verba parecida.',
   'Delivery caiu de 88 para 49 pedidos no Pixel e ficou acima do teto por pedido.',
   'Criativos: "Variedade" puxou o salão (49 conversas) e "Gift Pizza PRESENTEOLV15" o delivery (8 pedidos a R$ 25,31).',
   'Copacabana: 30,5% da verba foi pro vídeo de marca, e o pedido do delivery saiu a R$ 57,24. Lapa subiu a venda no Pixel de R$ 1.566,80 para R$ 2.617,00 (+67%) com o mesmo investimento.',
   'Google Ads segue parado desde 24/10, com o pagamento pendente.',
   'Pedido à Ghost em 14/12: dividir o "Todas as lojas" (R$ 1.340,16) por unidade, como o João pediu.'],
  'https://report.ghostlab7.com.br/olivers-pizza/2026-12-13/')

T_TMK = rc('r-tmk', 'Temakeria · Araruama',
  kpi('63', 'pedidos no cardápio', 'recorde da loja · eram 38 · 9 por dia')
  + kpi('R$ 5.805,54', 'faturamento no cardápio', '+71% · ticket R$ 92,15')
  + kpi('R$ 1.105,92', 'investido em mídia', '−17,2% contra a semana anterior')
  + kpi('R$ 17,55', 'de mídia por pedido', 'era R$ 35,15 · −50,1%'),
  '<div><b>Clientes novos</b><br>26 compraram pela primeira vez, eram 19</div>'
  '<div><b>Instagram</b><br>51 dos 63 pedidos chegaram pelo link da bio</div>'
  '<div><b>Criativo da semana</b><br>"Não aguento mais, chegou": 5 pedidos e 34 cadastros</div>',
  ['Melhor semana desde a inauguração, com menos verba.',
   'Jantar concentra a venda: 54 dos 63 pedidos entre 18h e 22h59.',
   'São Gonçalo não tem tráfego pago, só orgânico.'],
  'https://report.ghostlab7.com.br/temakeria-araruama/2026-12-13/')

T_OGR = rc('r-ogr', 'Ogro Steaks',
  kpi('R$ 646', 'investido no Meta Ads', 'era R$ 2.492 na semana da inauguração · −74% · toda a verba em São Gonçalo')
  + kpi('124 mil', 'views no Instagram', 'eram 220 mil · −44% · ainda 12x o nível de antes dos anúncios')
  + kpi('+700', 'seguidores no Instagram', '2.178 em duas semanas')
  + kpi('30 mil', 'views no Facebook', 'eram 131 mil · −77%'),
  '<div><b>#03 Tráfego pra LP de SG</b><br>R$ 381 → 166 páginas carregadas · R$ 2,30 cada, 2x mais caro</div>'
  '<div><b>#01 Vídeo de engajamento SG</b><br>R$ 146 → 1.116 visitas ao perfil · R$ 0,13 · acabou em 10/12</div>'
  '<div><b>#05 Tráfego pro Cardápio Digital</b><br>R$ 118 → 75 cardápios abertos · R$ 1,58 · cada pessoa viu 10,6 vezes</div>',
  ['A queda acompanha a verba: o vídeo de engajamento acabou em 10/12. De 11 a 13/12 o Instagram ficou estável, entre 15 e 16 mil views por dia, quase só com orgânico.',
   'Sem anúncio, rodou mais o que pede participação ("Acerte e ganhe um Ogro Bells", 8,4 mil views) e o que mostra quem faz o lanche (Jimmy e Igor, 5,6 mil).',
   'O Facebook só se mexe com verba: não esperar resultado orgânico dele.',
   'Próximo passo: criativo e público novos pra #05 e decisão da campanha de reconquista de SG.',
   'TikTok ainda não entra na medição.'],
  'https://grupo-rob.github.io/caderno-victorpob/geral/#dezembro').replace('relatório completo →','caderno do Victor →')

# ---------- página ----------
html = HEAD + f'''<body>
<style>
.prods{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin-top:18px}}
.prods figure{{margin:0;border-radius:14px;overflow:hidden;background:#fff;border:1px solid rgba(0,0,0,.08)}}
.prods img{{display:block;width:100%;height:auto!important;aspect-ratio:auto!important;object-fit:initial!important}}
.prods figure.combo{{grid-column:auto!important;max-width:none!important}}
.prods{{grid-template-columns:repeat(3,1fr)!important;align-items:start}}@media(max-width:900px){{.prods{{grid-template-columns:1fr!important}}}}
.prods figcaption{{padding:12px 14px;font-size:14px;line-height:1.45}}
.prods figcaption b{{display:block;font-size:15px;margin-bottom:2px}}
.combo .stage{{position:relative;background:#fff}}.combo .stage>img{{aspect-ratio:4/3!important;object-fit:contain!important}}
.combo .stage img.tk{{position:absolute;right:4%;bottom:6%;width:52%;border-radius:6px;transform:rotate(-5deg);box-shadow:0 14px 30px rgba(0,0,0,.45)}}
.tag2{{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;padding:3px 8px;border-radius:20px;margin-bottom:6px}}
.t-olv{{background:#111;color:#fff}}.t-tmk{{background:#EA8C3F;color:#202020}}.t-ogr{{background:#B22222;color:#fff}}.t-all{{background:#ddd;color:#222}}
.week{{display:grid;gap:12px;margin-top:18px}}
.week>div{{display:grid;grid-template-columns:150px 1fr;gap:16px;padding:16px 18px;border-radius:12px;background:#fff;border:1px solid rgba(0,0,0,.08)}}
.week b.d{{font-size:15px}}
.dist{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:18px}}
.dist>div{{padding:16px 18px;border-radius:12px;background:#fff;border:1px solid rgba(0,0,0,.08);border-left:5px solid #555}}
.dist b{{display:block;margin-bottom:4px}}
@media(max-width:640px){{.week>div{{grid-template-columns:1fr;gap:4px}}}}
</style>

<nav class="nav"><div class="wrap">
<a href="#inicio">Semanal 15/12</a><a href="#trafego">Tráfego da semana</a><a href="#noar">No ar</a><a href="#semana">Esta semana</a><a href="#tickets">Distribuição dos tickets</a>
</div></nav>

<header class="cover" id="inicio"><div class="wrap">
<div class="logos"><img src="img/olivers.svg" alt="{OLV}"><img src="img/tmk-badge.png" alt="Temakeria Universitária"><img src="img/ogro.svg" alt="Ogro Steaks" class="ogr"></div>
<div class="eyebrow">Marketing Grupo ROB · semanal do ROB · 15/12/2026</div>
<h1>Dezembro<br><i>em andamento.</i></h1>
<p>O tráfego da semana de 07 a 13/12, o que já está no ar e o que acontece até domingo. O calendário completo do mês segue no <a href="https://grupo-rob.github.io/calendario-dezembro-marcas/" target="_blank" rel="noopener" style="color:inherit">link de dezembro</a>.</p>
<div class="facts">
<div><b>10/12</b>Combos de Natal com a Coca-Cola no delivery da {OLV}</div>
<div><b>14/12</b>Christmas Ticket da {OLV} nos pedidos</div>
<div><b>15/12</b>Tickets da Temakeria e da Ogro prontos na gráfica</div>
<div><b>Jan/27</b>Sessão de fotos da ØLV SUSHI</div>
</div>
</div></header>

<section class="res" id="trafego"><div class="wrap sec" style="padding-bottom:56px">
<div class="eyebrow" style="color:var(--mute)">Reports semanais da Ghost de 14/12</div>
<h2>Tráfego da semana</h2>
<p class="sub">De 07 a 13/12, contra 30/11 a 06/12. Na {OLV}, Meta Ads e TagMe da rede; Copacabana e Lapa são contas dos franqueados, com report próprio, fora do total da rede. Na Temakeria, só Araruama tem mídia paga.</p>
<div class="rcs">{T_OLV}{T_TMK}{T_OGR}</div>
</div></section>

<section class="res" id="noar"><div class="wrap sec">
<div class="eyebrow" style="color:var(--mute)">Campanha de Natal</div>
<h2>No ar</h2>
<p class="sub">O que o cliente já encontra nos pedidos e nos canais.</p>
<div class="prods">
<figure class="combo"><div class="stage"><img src="img/pizza-rabanada.jpg" alt="Pizza de Rabanada"><img class="tk" src="img/christmas-ticket-olv.jpg" alt="Christmas Ticket {OLV} e Coca-Cola"></div><figcaption><span class="tag2 t-olv">{OLV}</span><b>Combos de Natal + Christmas Ticket</b>Combos com Coca-Cola 2L no delivery desde 10/12, dois deles com a Pizza de Rabanada. A partir de hoje, 14/12, o Christmas Ticket vai nos pedidos até 25/12: cupom NATALOLVCOCA pro próximo pedido no cardápio próprio, 1 uso por CPF, vale até 15/01.</figcaption></figure>
<figure><img src="img/ticket-tmk.jpg" alt="Ticket de Natal da Temakeria, frente e verso"><figcaption><span class="tag2 t-tmk">Temakeria</span><b>Ticket de Natal · pronto em 15/12</b>500 tickets pra São Gonçalo e Araruama. Cupom PRESENTENATAL: uma porção de Hot Rolls Tradicionais no próximo pedido acima de R$ 75, até 15/01/2027.</figcaption></figure>
<figure><img src="img/christmas-ticket-ogro-frente.jpg" alt="Christmas Ticket da Ogro, frente"><img src="img/christmas-ticket-ogro-verso.jpg" alt="Christmas Ticket da Ogro, verso"><figcaption><span class="tag2 t-ogr">Ogro</span><b>Ogro Ticket · pronto em 15/12</b>1.000 tickets pras 14 lojas, pro Natal e o Ano Novo. Cupom OGRO2027: 1 McManis de presente no próximo pedido acima de R$ 80, até 31/01/2027.</figcaption></figure>
</div>
</div></section>

<section class="res" id="semana"><div class="wrap sec">
<div class="eyebrow" style="color:var(--mute)">15 a 20/12</div>
<h2>Esta semana</h2>
<div class="week">
<div><b class="d">Ter 15/12</b><span><span class="tag2 t-all">Temakeria e Ogro</span><br>Tickets saem da gráfica.</span></div>
<div><b class="d">Ter 15/12</b><span><span class="tag2 t-tmk">Temakeria</span><br>Tickets vão pra fábrica da {OLV} em Itaipuaçu, que distribui pra Temakeria Araruama e São Gonçalo. Comunicado às unidades já enviado.</span></div>
<div><b class="d">Ter 15/12</b><span><span class="tag2 t-ogr">Ogro</span><br>Logística dos tickets fechada na ligação com a Clarissa. Comunicado às unidades a fazer.</span></div>
<div><b class="d">Réveillon</b><span><span class="tag2 t-olv">ØLV SUSHI</span><br>Identidade visual aprovada. A designer finaliza o brandbook, a paleta e as aplicações. Em produção as peças do Réveillon: plaquinha apresentando a marca, banner e afins.</span></div>
<div><b class="d">Janeiro</b><span><span class="tag2 t-olv">ØLV SUSHI</span><br>Sessão de fotos do cardápio, adiada de 16/12. Data em alinhamento.</span></div>
</div>
</div></section>

<section class="res" id="tickets"><div class="wrap sec" style="padding-bottom:64px">
<div class="eyebrow" style="color:var(--mute)">Logística</div>
<h2>Distribuição dos tickets</h2>
<p class="sub">Os tickets saem da gráfica em 15/12. Temakeria definida; Ogro a fechar em 15/12 com a Clarissa.</p>
<div class="dist">
<div style="border-left-color:#EA8C3F"><b>Temakeria Araruama e São Gonçalo</b>A Manu envia pra fábrica da {OLV} em Itaipuaçu, e a fábrica entrega nas duas unidades. Comunicado via Databite já enviado.</div>
<div style="border-left-color:#B22222"><b>Ogro · em aberto, revisar em 15/12</b>Proposta: a fábrica leva os da Ogro São Gonçalo junto com a entrega da Temakeria SG, e os das outras lojas ficam com a Larissa e a Clarissa pra distribuir. Comunicado via Databite ainda a fazer.</div>
<div style="border-left-color:#555"><b>Dinâmica nas lojas</b>Todos os pedidos saem com o ticket, grampeado na pontinha do saco. A data de início sai quando as unidades receberem.</div>
</div>
</div></section>

</body></html>
'''
open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'index.html'), 'w').write(html)
print('ok', len(html))
