import html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
base_css = open(os.path.join(HERE, 'base.css')).read()
E = html.escape
OLVN = "Øliver's"

ST = {'ok': 'fechado', 'wip': 'em fechamento', 'tbd': 'a confirmar', 'prop': 'proposta', 'wait': 'aguardando Emeric'}

def chip(s):
    return f'<span class="st st-{s}">{ST[s]}</span>'

def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'

# ---------- CALENDÁRIO PRA ALLINE: [data, ação, tipo, canal, status] ----------
CAL_OLV = [
 ["01 a 31/12", "Pizza de Rabanada no cardápio", "Venda", "Todos os canais", "ok"],
 ["01/12", "Influenciadores recebem a Pizza de Rabanada", "Marketing", "Instagram", "ok"],
 ["01 a 31/12", "Tráfego da Rabanada: topo, meio e fundo", "Marketing", "Meta Ads", "ok"],
 ["até 05/12", "Fim da ação com o Gatola da Cartola", "Marketing", "Cardápio e redes", "ok"],
 ["dezembro", "Collabs da Rabanada com influenciadoras", "Marketing", "Instagram", "wip"],
 ["dezembro", "Campanha 360 Zona Sul pra loja de Copacabana, que teve baixa de faturamento, junto com a Ogro: 10 influenciadores em permuta, 2 pagos, academias, escolas e universidades", "Marketing", "Instagram e local", "wip"],
 ["10/12", "Início da campanha de Natal com a Coca-Cola + banner no cardápio próprio", "Venda", "Delivery e cardápio próprio", "wip"],
 ["10 a 25/12", "Ativação com influenciadores pro Natal Coca-Cola", "Marketing", "Instagram", "wip"],
 ["10/12", "Entrega dos materiais de marketing pra Piratininga (quadros em 10/12, impressos o possível também em 10/12) · tráfego de topo a partir de 10/12 (a confirmar) · LP pronta", "Marketing", "Franqueada e Meta Ads", "wip"],
 ["14 a 25/12", "Christmas Ticket nos pedidos: cupom NATALOLVCOCA pro próximo pedido (cardápio próprio, 1 uso por CPF, até 15/01), 45 Mega Premiados", "Venda", "Delivery", "wip"],
 ["até 20/12", "Piratininga: 10 influenciadores validados pela franqueada", "Marketing", "Instagram", "wip"],
 ["16/12", "Aniversário Unidade Niterói, 3 anos: cupom NIT3ANOS de 16 a 23/12 (R$ 20 OFF, pedido mínimo acima de R$ 100)", "Venda", "Cardápio próprio", "ok"],
 ["17/12", "Aniversário Unidade Copacabana, 2 anos: cupom COPA2ANOS de 17 a 23/12, só delivery (R$ 20 OFF, pedido mínimo acima de R$ 100)", "Venda", "Cardápio próprio", "ok"],
 ["16 e 17/12", "Niterói e Copacabana: top 3 clientes ganham uma Pizza Pequena de Rabanada (ou outro sabor, custo a confirmar com estratégia)", "Marketing", "CRM", "tbd"],
 ["19/12", "Save the Date de Piratininga", "Marketing", "Instagram", "ok"],
 ["até 10/12", "Reservas do Réveillon Araruama abertas (limite pra ter bons resultados e loja lotada)", "Venda", "Salão Araruama", "wip"],
 ["07/12", "Horários de fim de ano das lojas em todos os canais", "Marketing", "Instagram, Google e canais", "ok"],
 ["24/12", "Lojas fechadas, menos a Lapa (18h às 4h)", "Venda", "Todos os canais", "ok"],
 ["25/12", "Natal · fim do Natal com a Coca-Cola", "Venda", "Delivery", "ok"],
 ["26/12", "Aniversário Unidade São Gonçalo, 4 anos: cupom SG4ANOS de 26/12 a 02/01 (R$ 20 OFF, pedido mínimo acima de R$ 100) e top 3 clientes ganham uma Pizza Pequena de Rabanada (ou outro sabor, custo a confirmar)", "Venda", "Cardápio próprio", "tbd"],
 ["28/12", "Aniversário Unidade Cabo Frio, 5 anos: cupom CF5ANOS de 28/12 a 04/01 (R$ 20 OFF, pedido mínimo acima de R$ 100) e top 3 clientes ganham uma Pizza Pequena de Rabanada (ou outro sabor, custo a confirmar)", "Venda", "Cardápio próprio", "tbd"],
 ["28/12", "Resultado do Engajado do Mês de Natal", "Marketing", "Instagram", "wip"],
 ["31/12", "Réveillon Øliver's Araruama, só com reserva · demais lojas fechadas", "Venda", "Salão Araruama", "wip"],
 ["31/12", "ØLV SUSHI: display com QR no Réveillon pra cadastro, com presente pra quem se cadastrar (a confirmar)", "Marketing", "Salão Araruama", "tbd"],
 ["15/01", "Inauguração de Piratininga, possivelmente em 15/01 (era 08/01, uma semana pra frente) · cupons de inauguração (fechar com a Alline pros impressos)", "Venda", "Salão e delivery", "tbd"],
]
CAL_TMK = [
 ["01 e 03/12", "Influenciadoras recebem o SushiTone e falam do produto: Vanessa e Emanuele (Araruama), Tata Monteiro (SG)", "Marketing", "Instagram", "ok"],
 ["a partir de 04/12", "Mini SushiTone no cardápio das duas lojas, R$ 31,90 · Combinado de Natal em Araruama", "Venda", "Todos os canais", "ok"],
 ["a partir de 06/12", "São Gonçalo abre aos domingos", "Venda", "Todos os canais", "ok"],
 ["dezembro", "Collabs De SG pro Mundo e Nit Dicas com o Mini SushiTone", "Marketing", "Instagram e TikTok", "ok"],
 ["14 a 23/12", "Contagem de pedidos de Natal nos stories, até a folga de 24/12", "Venda", "Instagram", "wip"],
 ["18/12", "2ª parcela do 13º: jantar de sexta resolvido com temaki", "Venda", "Cardápio próprio", "wip"],
 ["até 10/12", "Funcionamento das lojas nas festas de fim de ano (Reels, stories e destaque)", "Marketing", "Instagram e Google", "wip"],
 ["24/12", "Lojas fechadas · só story de comunicado", "Venda", "Todos os canais", "ok"],
 ["25/12", "Ceia alternativa de Natal · SG abre no horário normal, Araruama a partir das 18h", "Venda", "Todos os canais", "wip"],
 ["25/12", "Cupom especial de Natal pro dia em que as lojas abrem (sugestão, valor a confirmar com estratégia)", "Venda", "Cardápio próprio", "tbd"],
 ["31/12", "Lojas fechadas · só story de comunicado", "Venda", "Todos os canais", "ok"],
 ["01/01", "Primeira refeição de 2027 · horário normal nas duas lojas", "Venda", "Todos os canais", "wip"],
]
CAL_OGR = [
 ["01 a 31/12", "Ogro Bells no ar, banner nas 14 lojas", "Venda", "Cardápio Digital", "ok"],
 ["03/12", "10 influenciadores de SG recebem, cada um com cupom próprio (nome + 10)", "Marketing", "Instagram", "ok"],
 ["04/12", "Inauguração da Ogro São Gonçalo + giveaway · cupons OGROSG (20%), OGRO10 (impressos) e MCMANIS (LP)", "Venda", "Salão e delivery SG", "ok"],
 ["04/12 a 17/01", "Tráfego pós-inauguração de SG: LP e Cardápio Digital", "Marketing", "Meta Ads", "ok"],
 ["dezembro", "Campanha 360 Zona Sul pra loja de Copacabana, que teve baixa de faturamento, junto com a Øliver's", "Marketing", "Meta Ads e Instagram", "wip"],
 ["10 a 31/12", "Farm Frites: Ogro Bells + batata, caminho A ou B (a confirmar)", "Venda", "Delivery", "tbd"],
 ["a partir de 14/12", "Christmas Ticket NATALOGRO: cupom de R$ 30 ou R$ 50 pro próximo pedido, tiragem limitada de 1.000 (R$ 360), independente da Farm Frites (margem a confirmar com a Alline)", "Venda", "Delivery", "tbd"],
 ["10 a 12/12", "Envio do combo Ogro Bells pros influenciadores (a confirmar)", "Marketing", "Instagram", "tbd"],
 ["10 a 23/12", "Natal da Firma: combo pra pedidos de grupo, 5 burgers ou mais, em Copacabana e Botafogo leva batata família, cupom complementar se for o caso (a confirmar depois da reunião de 08/12)", "Venda", "Delivery Zona Sul", "tbd"],
 ["10 a 23/12", "Meta Ads nas regiões em atenção: Copacabana, Macaé, Araruama e Ilha, que não bateram a meta de novembro (proposta)", "Marketing", "Meta Ads", "prop"],
 ["10 a 31/12", "Anúncios pra pedidos de grupo: confras de fim de ano, Réveillon e pós-trabalho", "Marketing", "Meta Ads", "prop"],
 ["11 a 23/12", "Amigo Ogro: 20 histórias escolhidas, entrega de 21 a 23/12", "Marketing", "Instagram", "prop"],
 ["25/12", "Natal · Já deu por 2026", "Marketing", "Redes", "ok"],
 ["26 a 28/12", "SEMPASSAS: 10% pra quem cansou da sobra da ceia", "Venda", "Delivery", "ok"],
 ["dezembro", "Panfleto nos pedidos da Øliver's e da Temakeria, Vida de Ogro aos sábados, TikTok e 2 disparos de WhatsApp por semana", "Marketing", "Redes e WhatsApp", "ok"],
]

def caltable(rows, brand):
    tr = ''.join(f'<tr><td class="d">{E(r[0])}</td><td>{E(r[1])}</td><td><span class="ty ty-{r[2][0].lower()}">{r[2]}</span></td><td>{E(r[3])}</td><td>{chip(r[4])}</td></tr>' for r in rows)
    return (f'<div class="tblwrap"><table class="cal" data-brand="{brand}"><thead><tr><th>Data</th><th>Ação</th><th>Tipo</th><th>Canal</th><th>Status</th></tr></thead><tbody>{tr}</tbody></table></div>'
            f'<button class="copy" type="button" data-brand="{brand}">Copiar pra planilha</button>')

def timeline(rows):
    return '<div class="tl">' + ''.join(f'<div class="it"><span class="dt">{E(r[0])}</span><span>{E(r[1])} {chip(r[4])}</span></div>' for r in rows) + '</div>'

# ---------- FEED ØLIVER'S ----------
FEED = [("02","O Diário da ØLV · Obrigado, fornecedores"),("03","Retrospectiva 2026 · collab Sabryna"),("04","Grinch da Rabanada"),("05","Trincado até o verão"),("06","Reels Simpatias pra 2027 · collab Nat Bianchi"),("07","Collab influ · Rabanada"),("08","Reels Rabanada · Todo dezembro · collab Deborah"),("09","Quem é você na mesa"),("10","Carrossel do Natal com a Coca · collab Roberta"),("11","Reels Presencial"),("12","Reels das 7 ondinhas · Réveillon"),("13","Memes de dezembro"),("14","Reels montagem da Marie"),("15","It's time · Rabanada"),("16","Namorado x pizza"),("17","Meme · come uma pensando em outra"),("18","Um pedaço só? · Rabanada"),("19","POV: último sábado antes do Natal"),("20","Reservas abertas · Réveillon"),("21","Horários das lojas"),("22","Seleção dos 5 sabores"),("23","Rabanada · É MUITO importante que você aceite"),("24","Accio pizza!"),("25","Feliz Natal"),("27","Enquanto a Emily tá em Paris…"),("28","Reservado pra trend da semana"),("29","Dívida de pizza"),("30","Targaryen · Meta pra 2027"),("31","Welcome 2027")]
feed_html = '<div class="feed">' + ''.join(f'<div><b>{d}</b>{E(t)}</div>' for d, t in FEED) + '</div>'

# ---------- RESULTADOS ----------
def kpi(v, l, s=''):
    return f'<div class="kpi"><b>{v}</b><span>{l}</span>' + (f'<small>{s}</small>' if s else '') + '</div>'

RES_OLV = (kpi('R$ 14.784,93', 'investido em mídia paga', '−38,4% contra outubro · Google parado desde 23/10')
 + kpi('422', 'reservas no TagMe', 'eram 435 · 235 vieram do Meta')
 + kpi('+1.148%', 'retorno das reservas do Meta', 'R$ 9.402,63 → 235 reservas, 2.133 pessoas · R$ 40,01 por reserva')
 + kpi('+209%', 'delivery no Meta', 'R$ 2.029,21 → 52 pedidos, R$ 6.262,60 em vendas'))
RES_OLV_FR = ('<div class="mini"><div><b>Copacabana</b> · conta do franqueado<br>R$ 3.637,65 → 104 pedidos · R$ 34,98 por pedido · +242%</div>'
 '<div><b>Lapa</b> · conta do franqueado<br>R$ 1.164,08 → 30 pedidos · R$ 38,80 por pedido · +142%</div>'
 '<div><b>Cardápio próprio</b> · 9 lojas<br>R$ 141.957,96 em 1.165 compras · 1,83% das visitas compram</div></div>')
RES_OLV_PTS = ul(['A verba caiu 38% e as reservas ficaram quase iguais: o salão é o canal que mais devolve.',
 'Delivery por loja de volta em Niterói, São Gonçalo e Maricá desde 01/12, com meta de pedido a até R$ 40.',
 'Google: regularizar o pagamento e religar a busca da marca e a reserva por loja.',
 'Lojas marcam comparecimento no TagMe a partir de 07/12.'])

RES_TMK = (kpi('R$ 4.392,72', 'investido em mídia · Araruama', '−24,5% contra outubro, redução prevista')
 + kpi('147', 'pedidos no cardápio', '+10,5% · eram 133')
 + kpi('R$ 13.932,21', 'faturamento no cardápio', '+2,2% · ticket R$ 94,78')
 + kpi('R$ 29,88', 'de mídia por pedido', 'era R$ 43,72 · −31,6%'))
RES_TMK_FR = ('<div class="mini"><div><b>Black Friday</b><br>a melhor semana do mês: 50 pedidos, 7,1 por dia</div>'
 '<div><b>Criativo campeão</b><br>Primeiro pedido com presente: R$ 80,22 → 8 pedidos, R$ 10,03 cada</div>'
 '<div><b>São Gonçalo</b> · cardápio próprio<br>R$ 11.826,55 em 185 compras · 34,8% dos carrinhos viram compra</div></div>')
RES_TMK_PTS = ul(['Com menos verba, mais pedido: o criativo "Primeiro pedido com presente" vira base de dezembro e janeiro.',
 'Fora da Black, 3,7 a 4,7 pedidos por dia: dezembro precisa manter o ritmo da semana da Black.'])

RES_OGR = (kpi('105%', 'da meta de novembro na rede', '7 de 13 unidades acima da meta')
 + kpi('+10,9%', 'faturamento contra outubro', 'vendas em variação, sem valores')
 + kpi('+12,2%', 'pedidos contra outubro', 'na rede, 13 unidades'))
RES_OGR_FR = ('<div class="mini"><div><b>Black e Pós-Black</b><br>R$ 1.000 cada, usados por inteiro de 26/11 a 02/12</div>'
 '<div><b>SG · expectativa</b><br>Vídeo de topo: R$ 1.154,22 → 3.788 visitas ao perfil, R$ 0,30 cada</div></div>')
RES_OGR_PTS = ul(['Copacabana, Macaé, Araruama e Ilha não bateram a meta de novembro: proposta de Meta Ads por 14 dias nessas lojas (10 a 23/12).',
 'Toda oferta passa por pedido de teste antes de ir ao ar (lição da Black a R$ 1,00).'])

# ---------- 1a semana de dezembro (30/11 a 06/12) ----------
WK_OLV = (kpi('R$ 4.526,51', 'investido · Meta da rede', '−6,1% contra a semana anterior · Google parado')
 + kpi('108', 'reservas no TagMe', '687 pessoas · eram 89 · 50 vieram do Meta')
 + kpi('R$ 41,48', 'por reserva do Meta', '−31% · dentro da referência de R$ 49,50')
 + kpi('88', 'pedidos de delivery pelo Meta', '+41,9% · 26 das campanhas de delivery, a R$ 37,52 cada'))
WK_OLV_FR = ('<div class="mini"><div><b>Copacabana</b> · conta do franqueado<br>R$ 879,65 → 12 pedidos, R$ 73,30 cada · 38 cadastros</div>'
 '<div><b>Lapa</b> · conta do franqueado<br>R$ 380,70 → 16 pedidos · 76 cadastros</div>'
 '<div><b>Criativos</b><br>Delivery: "40 Sabores", 6 pedidos a R$ 7,19 · Salão: "Variedade", 64 conversas a R$ 6,19</div></div>')
WK_OLV_PTS = ul(['O salão segue puxando: mais reservas com menos verba no salão (R$ 2.883,88 → R$ 2.074,25).',
 'Delivery acima do teto de R$ 27 por pedido em todas as lojas; Cabo Frio é a mais cara.',
 'Google Ads parado desde 24/10 por pagamento recusado.'])
WK_TMK = (kpi('R$ 1.335,56', 'investido · Araruama', '+25,7% · alcance de 46.445 pessoas, +58,9%')
 + kpi('38', 'pedidos no cardápio', 'eram 50 na Black · semanas comuns de novembro: 26 a 33')
 + kpi('R$ 3.394,53', 'faturamento no cardápio', 'ticket R$ 89,33 · 19 clientes novos')
 + kpi('R$ 35,15', 'de mídia por pedido', 'R$ 21,25 na Black · R$ 29,88 na média de novembro'))
WK_TMK_FR = ('<div class="mini"><div><b>Cadastro com cupom</b><br>66 cadastros, R$ 6,65 cada · eram 41</div>'
 '<div><b>Criativo da semana</b><br>"Japa pra chamar de nossa": 4 pedidos a R$ 23,92</div>'
 '<div><b>Jantar</b><br>29 dos 38 pedidos entre 18h e 22h59</div></div>')
WK_TMK_PTS = ul(['Depois da Black, ritmo de 5,4 pedidos por dia, acima de novembro: manter com o Mini SushiTone.',
 'São Gonçalo não tem tráfego pago, só orgânico.'])
WK_OGR = (kpi('5x', 'a melhor inauguração do Ogro', 'São Gonçalo, de 04 a 06/12 · 67% dos pedidos de sexta pelo Cardápio Digital')
 + kpi('R$ 5.675,31', 'investido de 23/11 a 06/12', 'de R$ 9.000 aprovados até 17/01')
 + kpi('700', 'cadastros na LP de SG', '522 da campanha de cadastro, a R$ 4,78 cada')
 + kpi('6.451', 'cliques no link em SG', 'R$ 0,60 por clique · 96 mil pessoas alcançadas'))
WK_OGR_FR = ('<div class="mini"><div><b>Redes · 8 posts de SG</b><br>128.780 visualizações · 1.188 seguidores novos</div>'
 '<div><b>SG · pós-inauguração</b><br>LP e Cardápio Digital desde 04/12, até 17/01: R$ 204,55 → 135 páginas e 50 cardápios abertos</div></div>')
WK_OGR_PTS = ul(['Só 21% dos cliques esperaram a página carregar: olhar a velocidade da LP e do Cardápio Digital no celular.',
 'O pedido do Cardápio Digital ainda não chega ao Meta: ainda não dá pra contar pedidos vindos de anúncio.'])

def rescard(cls, name, kpis, fr, pts, link, k='Pra dezembro'):
    return (f'<article class="rc {cls}"><header><h3>{name}</h3><a href="{link}" target="_blank" rel="noopener">relatório completo →</a></header>'
            f'<div class="kpis">{kpis}</div>{fr}<div class="pts"><div class="k">{k}</div>{pts}</div></article>')

RESULTS = (rescard('r-olv', "Øliver's · rede", RES_OLV, RES_OLV_FR, RES_OLV_PTS, 'https://dev-seven7.github.io/novembro-parcial-marcas/01-12/#olivers')
 + rescard('r-tmk', 'Temakeria · Araruama e SG', RES_TMK, RES_TMK_FR, RES_TMK_PTS, 'https://dev-seven7.github.io/novembro-parcial-marcas/01-12/#temakeria')
 + rescard('r-ogr', 'Ogro Steaks · rede', RES_OGR, RES_OGR_FR, RES_OGR_PTS, 'https://dev-seven7.github.io/caderno-victorpob/geral/'))
WEEK = (rescard('r-olv', "Øliver's · rede", WK_OLV, WK_OLV_FR, WK_OLV_PTS, 'https://report.ghostlab7.com.br/olivers-pizza/2026-12-06/', 'De olho')
 + rescard('r-tmk', 'Temakeria · Araruama', WK_TMK, WK_TMK_FR, WK_TMK_PTS, 'https://report.ghostlab7.com.br/temakeria-araruama/2026-12-06/', 'De olho')
 + rescard('r-ogr', 'Ogro Steaks · leitura de 07/12', WK_OGR, WK_OGR_FR, WK_OGR_PTS, 'https://dev-seven7.github.io/caderno-victorpob/geral/', 'De olho'))


import re as _re
BR = {'olv':"Øliver's",'tmk':'Temakeria','ogr':'Ogro'}
ALL = [(r,'olv') for r in CAL_OLV]+[(r,'ogr') for r in CAL_OGR]+[(r,'tmk') for r in CAL_TMK]
def _day(d):
    if d in ('dezembro','2ª semana') or d.startswith('01 a 31/12'): return 'mes'
    if '/12' not in d: return 'jan'
    m=_re.search(r'(\d{2})', d); return int(m.group(1))
def _short(t):
    return _re.split(r':| \(| · ', t)[0].strip()
cells={}; mes=[]; jan=[]
for r,b in ALL:
    k=_day(r[0])
    (mes if k=='mes' else jan if k=='jan' else cells.setdefault(k,[])).append((r,b))
def _ev(r,b,show_date=True):
    dt = f'<small>{E(r[0])}</small>' if show_date else ''
    return f'<div class="ev b-{b}" title="{E(BR[b]+" · "+r[0]+" · "+r[1])}"><b>{r[2][0]}</b> {E(_short(r[1]))}{dt}</div>'
grid=['<div class="mgrid">']+[f'<div class="dow">{d}</div>' for d in ['seg','ter','qua','qui','sex','sáb','dom']]+['<div class="cell empty"></div>']
for d in range(1,32):
    evs=cells.get(d,[])
    cls='cell'+(' has' if evs else ' none')+(' closed' if d in (24,31) else '')
    inner=''.join(_ev(r,b, r[0].strip()!=f'{d:02d}/12') for r,b in evs)
    grid.append(f'<div class="{cls}"><div class="n">{d:02d}</div>{inner}</div>')
grid.append('</div>')
strip=lambda title,items: f'<div class="strip"><div class="k">{title}</div>'+''.join(_ev(r,b) for r,b in items)+'</div>'
def _sortkey(x):
    k=_day(x[0][0]); return (0 if k=='mes' else 2 if k=='jan' else 1, 0 if k in('mes','jan') else k)
lis=''.join(f'<li data-row="{E(r[0]+chr(9)+BR[b]+chr(9)+r[1]+chr(9)+r[2]+chr(9)+r[3]+chr(9)+ST[r[4]])}"><i class="sw b-{b}"></i><b>{E(r[0])}</b> · {E(BR[b])} · {E(r[1])} {chip(r[4])}</li>' for r,b in sorted(ALL,key=_sortkey))
CAL_HTML = strip('O mês todo',mes)+''.join(grid)+strip('Começo de janeiro',jan)+f'<details class="fd" style="border-color:#ddd"><summary>Ver em lista, por data</summary><ul id="lista" class="lista">{lis}</ul></details>'

extra_css = """
/* status e tipo */
.st{display:inline-block;font:700 10.5px/1 'Geist',sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:4px 7px;border-radius:999px;vertical-align:2px;white-space:nowrap;margin-left:4px}
.st-ok{background:#1f6b3a;color:#fff}.st-wip{background:#b7791f;color:#fff}.st-tbd{background:#6E675E;color:#fff}.st-prop{background:#C4A46C;color:#1a1a1a}.st-wait{background:#EA8C3F;color:#1a1a1a}
.ty{font:700 11px 'Geist',sans-serif;padding:3px 8px;border-radius:6px;white-space:nowrap}
.ty-v{background:#111;color:#fff}.ty-m{background:#fff;color:#111;border:1px solid #111}
/* resultados */
.res{background:var(--paper);color:var(--ink)}
.res h2{font:400 clamp(32px,5vw,52px)/1 'Baskervville',serif}
.rcs{display:grid;gap:16px}
.rc{background:#fff;border-radius:16px;padding:20px;border-top:8px solid #000}
.rc.r-tmk{border-top-color:#EA8C3F}.rc.r-ogr{border-top-color:#B22222}
.rc header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.rc h3{margin:0;font:400 26px 'Baskervville',serif}
.rc.r-tmk h3{font:800 21px 'Montserrat',sans-serif}.rc.r-ogr h3{font:400 24px 'Anton',sans-serif;text-transform:uppercase;letter-spacing:.01em}
.rc header a{font-size:13px;color:var(--mute)}
.kpis{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}
.kpi{background:var(--paper);border-radius:12px;padding:12px 14px}
.kpi b{display:block;font:800 26px/1.1 'Geist',sans-serif;letter-spacing:-.02em}
.kpi span{display:block;font-weight:600;font-size:13.5px}
.kpi small{display:block;color:var(--mute);font-size:12.5px;line-height:1.4;margin-top:4px}
.mini{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));margin-top:10px;font-size:13.5px}
.mini div{border:1px solid var(--rule);border-radius:12px;padding:10px 14px}
.pts{margin-top:12px}.pts .k{font:800 11px 'Geist',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.pts ul{margin:6px 0 0;padding-left:18px;font-size:14px}
.note{font-size:13px;color:var(--mute);margin-top:14px}
/* tabela Alline */
.alline{background:#fff;color:#111}
.alline h2{font:400 clamp(32px,5vw,52px)/1 'Baskervville',serif}
.alline h3{margin:28px 0 10px;font:800 13px 'Geist',sans-serif;letter-spacing:.14em;text-transform:uppercase;display:flex;align-items:center;gap:10px}
.alline h3 i{width:14px;height:14px;border-radius:4px;display:inline-block}
.tblwrap{overflow-x:auto;border:1px solid var(--rule);border-radius:12px}
table.cal{width:100%;border-collapse:collapse;font-size:13.5px;min-width:640px}
table.cal th{text-align:left;font:700 11px 'Geist',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);background:var(--paper);padding:10px 12px}
table.cal td{padding:9px 12px;border-top:1px solid var(--rule);vertical-align:top}
table.cal td.d{font-weight:800;white-space:nowrap}
.copy{margin-top:10px;font:600 13px 'Geist',sans-serif;padding:8px 14px;border-radius:999px;border:1px solid #111;background:#111;color:#fff;cursor:pointer}
.copy.done{background:#1f6b3a;border-color:#1f6b3a}
.legend{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:13px;color:var(--mute)}
/* calendário único */
.sw{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:6px}
.b-olv{--c:#000}.b-ogr{--c:#B22222}.b-tmk{--c:#EA8C3F}
.sw.b-olv,.sw.b-ogr,.sw.b-tmk{background:var(--c)}
.legend.bl{margin-bottom:16px;font-size:13.5px;color:#111}
.mgrid{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.mgrid .dow{font:700 11px 'Geist',sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);padding:4px 6px}
.cell{min-height:96px;border:1px solid var(--rule);border-radius:10px;padding:6px;background:#fff;min-width:0}
.cell.empty{border:0;background:none}
.cell.closed{background:repeating-linear-gradient(135deg,#fff 0 8px,#f3f1ed 8px 16px)}
.cell .n{font:400 18px 'Baskervville',serif;margin-bottom:4px}
.ev{font-size:11.5px;line-height:1.3;border-left:4px solid var(--c);background:color-mix(in srgb,var(--c) 10%,#fff);border-radius:5px;padding:4px 6px;margin-top:4px;overflow-wrap:anywhere}
.ev.b-olv{background:#111;color:#fff;border-left-color:#111}
.ev.b-ogr{background:#B22222;color:#fff}
.ev.b-tmk{background:#EA8C3F;color:#1a1a1a}
.ev b{font-size:10px;opacity:.75;margin-right:2px}
.ev small{display:block;opacity:.8;font-size:10.5px}
.strip{border:1px solid var(--rule);border-radius:12px;padding:10px 12px;margin:0 0 10px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.strip .k{font:800 11px 'Geist',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);margin-right:6px}
.strip .ev{margin:0}
.lista{list-style:none;padding:0;margin:10px 0 0;font-size:13.5px}
.lista li{padding:7px 0;border-top:1px solid var(--rule)}
@media (max-width:760px){
 .mgrid{grid-template-columns:1fr}.mgrid .dow,.cell.empty,.cell.none{display:none}
 .cell{min-height:0;display:grid;grid-template-columns:44px 1fr;gap:0 10px;align-items:start}
 .cell .n{grid-row:span 20}.cell .ev{grid-column:2}
}
/* decidir */
.decide{background:#000;color:#F7F7F7}
.decide h2{font:400 clamp(32px,5vw,52px)/1 'Baskervville',serif;margin:6px 0 18px}
.dgrid{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}
.dgrid div{border:1px solid #2a2a2a;border-radius:14px;padding:14px 16px}
.dgrid b{display:block;font:400 22px 'Baskervville',serif;margin-bottom:4px}
.dgrid span{font-size:14px;color:#cfc9c0}
.prods{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,480px));gap:18px;margin-top:18px}.prods figure{margin:0;border-radius:14px;overflow:hidden;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}.prods img{display:block;width:100%;aspect-ratio:4/3;height:auto;object-fit:cover}.prods img.fit{object-fit:contain;background:#7d1a24}.prods figcaption{padding:12px 14px;font-size:14px;line-height:1.4}.prods figcaption b{display:block;font-size:15px}
.prods figure.combo{grid-column:span 2;max-width:760px}.combo .stage{position:relative;background:#fff}.combo .stage>img{aspect-ratio:4/3;object-fit:contain}.combo .stage img.tk{position:absolute;right:4%;bottom:6%;width:52%;aspect-ratio:auto;height:auto;object-fit:initial;border-radius:6px;transform:rotate(-5deg);box-shadow:0 14px 30px rgba(0,0,0,.45)}@media(max-width:640px){.prods figure.combo{grid-column:auto}}
.tkimgs{display:grid;gap:10px;margin-top:14px}.tkimgs img{display:block;width:100%;border-radius:8px}
.dgrid>div{border-left-width:5px}.dgrid .d-ogr{border-left-color:#B22222}.dgrid .d-olv{border-left-color:#fff}.dgrid .d-all{border-left-color:#555}
.tgs{margin:0 0 8px;display:flex;gap:6px;flex-wrap:wrap}.tg{font:700 10px/1 "Geist",sans-serif;letter-spacing:.08em;text-transform:uppercase;padding:5px 8px;border-radius:999px;font-style:normal}
.tg.b-olv{background:#fff;color:#000}.tg.b-ogr{background:#B22222;color:#fff}.tg.b-tmk{background:#EA8C3F;color:#1A1A1A}.tg.b-rob{background:#3a3a3a;color:#fff}
/* feed */
details.fd{margin-top:14px;border:1px solid #000;border-radius:14px;background:#fff;padding:14px 18px}
details.fd summary{cursor:pointer;font-weight:700}
.feed{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:6px 16px;margin-top:12px;font-size:13.5px}
.feed b{font:400 18px 'Baskervville',serif;margin-right:8px}
.quote{font:italic 400 clamp(22px,3.2vw,30px)/1.25 'Baskervville',serif;margin:0 0 6px}
/* propostas ogro */
.prop{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))}
.prop .card .when{font-size:12px}
.reco{margin-top:12px;background:#1A1A1A;color:#EBE8E5;border-radius:14px;padding:16px 20px}
.reco b{color:#C4A46C}
.src{font-size:13px;opacity:.7;margin-top:14px}
.src a{opacity:1}
"""

tmk_wait = '<div class="todo" style="max-width:720px"><div class="k">Aguardando o link do Emeric</div><p>Campanha, narrativa e arco da Temakeria entram quando o link da marca chegar. Abaixo, o que já está no calendário.</p></div>'

html_out = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Dezembro das marcas · calendário</title>
<meta name="robots" content="noindex, nofollow, noarchive">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@400;600;800&family=Baskervville:ital@0;1&family=Geist:wght@400;600;700;800&family=Italiana&family=Montserrat:wght@400;500;600;800;900&family=Permanent+Marker&display=swap" rel="stylesheet">
<style>
{base_css}
{extra_css}
</style>
</head>
<body>

<nav class="nav"><div class="wrap">
<a href="#inicio">Dezembro</a><a href="#novembro">Novembro em números</a><a href="#semana">1ª semana de dezembro</a><a href="#olivers">Øliver's</a><a href="#temakeria">Temakeria</a><a href="#ogro">Ogro Steaks</a><a href="#decidir">Pra decidir</a><a href="#alline">Calendário pra Alline</a><a href="#rede">Grupo ROB</a>
</div></nav>

<header class="cover" id="inicio"><div class="wrap">
<div class="logos"><img src="img/olivers.svg" alt="Øliver's"><img src="img/tmk-badge.png" alt="Temakeria Universitária"><img src="img/ogro.svg" alt="Ogro Steaks" class="ogr"></div>
<div class="eyebrow">Marketing Grupo ROB · semanal do ROB · 08/12/2026</div>
<h1>Dezembro<br><i>das marcas.</i></h1>
<p>Primeiro, o que novembro entregou no tráfego. Depois, a campanha de dezembro de cada marca: o nome, a narrativa e tudo o que pendura nela, com data. No fim, o calendário separado por marca pro calendário unificado da Alline.</p>
<a class="resumo" href="https://dev-seven7.github.io/novembro-parcial-marcas/resumo/" target="_blank" rel="noopener"><b>Novembro em 2 minutos</b> · resumo das marcas, tráfego e campanhas →</a>
<div class="facts">
<div><b>01/12</b>Rabanada, SushiTone e Ogro Bells no cardápio</div>
<div><b>04/12</b>Inauguração da Ogro São Gonçalo</div>
<div><b>10/12</b>Início da campanha de Natal com a Coca-Cola</div>
<div><b>14/12</b>Segunda fase da Øliver's com a Coca-Cola no delivery, com os tickets</div>
<div><b>14/12</b>Tickets natalinos na Ogro: começa a campanha de Natal</div>
<div><b>31/12</b>Réveillon Araruama + lançamento ØLV SUSHI</div>
</div>
</div></header>

<!-- ================= NOVEMBRO ================= -->
<section class="res" id="novembro"><div class="wrap sec" style="padding-bottom:56px">
<div class="eyebrow" style="color:var(--mute)">Recap da semanal de 01/12</div>
<h2>Novembro em números</h2>
<p class="sub">O tráfego de cada marca no mês fechado de novembro, com o que muda em dezembro. Fontes: report mensal da Ghost, funil do cardápio próprio (Accon) e caderno geral do Victor.</p>
<div class="rcs">{RESULTS}</div>
<p class="note">Pedidos e vendas do delivery vêm do Pixel do Meta e podem estar acima do real. O retorno das reservas é estimado (pessoas × R$ 55). Ogro com vendas em variação, sem valores de faturamento.</p>
</div></section>

<section class="res" id="semana"><div class="wrap sec" style="padding-bottom:56px">
<div class="eyebrow" style="color:var(--mute)">Reports semanais da Ghost (07/12) e leitura do Victor (07/12)</div>
<h2>1ª semana de dezembro</h2>
<p class="sub">De 30/11 a 06/12, contra a semana da Black Friday (23 a 29/11). Na Ogro, a leitura do Victor de 23/11 a 06/12, com a inauguração de São Gonçalo.</p>
<div class="rcs">{WEEK}</div>
<p class="note">Øliver's: pedidos do Pixel do Meta, que podem estar acima do real; posts impulsionados pela equipe ficam fora. Temakeria: pedidos e faturamento do cardápio próprio (Google Analytics), sem iFood, telefone e WhatsApp.</p>
</div></section>



<!-- ================= ØLIVER'S ================= -->
<section class="olv" id="olivers"><div class="wrap brandhead">
<img src="img/olivers.svg" alt="Øliver's">
<div class="tag">Øliver's Pizza · campanha de dezembro</div>
<h2>Mesa cheia<br><i>até 2027.</i></h2>
<p class="quote">Dezembro é o mês em que a mesa da Øliver's não esvazia.</p>
<p style="max-width:62ch;opacity:.85;margin:0">Começa com a volta da Pizza de Rabanada, enche no Natal e na festa das lojas, e só levanta depois da virada no Réveillon de Araruama, com casa nova em Piratininga. Cada peça do mês mostra a Øliver's como o lugar, no salão ou no delivery, onde a mesa fica cheia de gente e de pizza.</p>
<div class="owner">Analista: Duda · revisão: Manu · <a href="https://dev-seven7.github.io/olivers-links/dezembro-mesa-cheia/" target="_blank" rel="noopener">link completo da marca →</a></div>
</div></section>

<div class="olv-body"><div class="wrap">
<section class="sec"><h2>Produto e ticket de Natal</h2><p class="sub">O que vai pra mesa e o que vai dentro do pedido.</p>
<div class="prods">
<figure class="combo"><div class="stage"><img src="img/pizza-rabanada.jpg" alt="Pizza de Rabanada" loading="lazy"><img class="tk" src="img/christmas-ticket-olv.jpg" alt="Christmas Ticket Øliver's e Coca-Cola" loading="lazy"></div><figcaption><b>Pizza de Rabanada + Christmas Ticket com a Coca-Cola</b>Rabanada no cardápio de 01 a 31/12, todos os canais. O ticket vai dentro dos pedidos de 14 a 25/12, com o cupom NATALOLVCOCA pro próximo pedido.</figcaption></figure>
</div></section>
<section class="sec"><h2>Arco narrativo</h2><p class="sub">Três momentos de mesa, da mesa que abre até a mesa da virada.</p>
<div class="arc">
<div class="card"><div class="when">Ato 1 · 01 a 13/12</div><h4>A mesa abre</h4><p><i>"Voltou a pizza que você espera o ano todo."</i></p>{ul(['Lançamento da Rabanada e influs','Retrospectiva "Nossas faixas de 2026"','Engajado do Mês de Natal','Zona Sul 360 em Copacabana'])}</div>
<div class="card hl"><div class="when">Ato 2 · 10 a 25/12</div><h4>A mesa enche</h4><p><i>"Sua mesa completa de Natal."</i></p>{ul(['Combos de Natal com Coca-Cola 2L a partir de 10/12','Christmas Ticket nos pedidos de 14 a 25/12','Aniversário Unidade Niterói (16/12) e Unidade Copacabana (17/12)','Save the Date de Piratininga'])}</div>
<div class="card"><div class="when">Ato 3 · 26/12 a 15/01</div><h4>A mesa da virada</h4><p><i>"Em Araruama, a virada tem endereço."</i></p>{ul(['Aniversário Unidade São Gonçalo (26/12) e Unidade Cabo Frio (28/12), com foco em venda','Réveillon '+OLVN+' Araruama e Welcome 2027','Horários das festas','Lançamento da ØLV SUSHI no Réveillon','Inauguração de Piratininga, possivelmente em 15/01'])}</div>
</div></section>

<section class="sec"><h2>O que pendura na campanha</h2><p class="sub">Produto, cupom, parceiro, influenciadores e tráfego.</p>
<div class="grid">
<div class="card hl"><div class="when">Parceiro · 10 a 25/12 · só delivery</div><h4>Natal com a Coca-Cola</h4>{ul(['Combos com Coca-Cola 2L, dois com Pizza de Rabanada, a partir de 10/12','Christmas Ticket de 14 a 25/12: cupom NATALOLVCOCA pro próximo pedido, no cardápio próprio, até 15/01','455 tickets normais e 45 Mega Premiados, divididos pelo faturamento do delivery','Arte e combos em aprovação com a Coca-Cola · <a href="https://dev-seven7.github.io/marketing-rede/dez-26/olivers-natal-coca/" target="_blank" rel="noopener">como funciona</a>'])}</div>
<div class="card"><div class="when">Cupons</div><h4>Do mês</h4>{ul(['NATALOLVCOCA · Christmas Ticket, 14 a 25/12 '+chip('wip'),'Aniversários das unidades: R$ 20 OFF com pedido mínimo acima de R$ 100, padrão da rede '+chip('ok'),'NIT3ANOS · Aniversário Unidade Niterói, 3 anos, 16 a 23/12 '+chip('ok'),'COPA2ANOS · Aniversário Unidade Copacabana, 2 anos, 17 a 23/12, só delivery '+chip('ok'),'SG4ANOS · Aniversário Unidade São Gonçalo, 4 anos, 26/12 a 02/01 '+chip('ok'),'CF5ANOS · Aniversário Unidade Cabo Frio, 5 anos, 28/12 a 04/01 '+chip('ok'),'Aniversários: só cardápio próprio, mesmo valor e pedido mínimo nas quatro, a confirmar com a Alline '+chip('tbd'),'Cupons inauguração Piratininga (fechar com a Alline pra inserir nos impressos) '+chip('tbd')])}</div>
<div class="card"><div class="when">Influenciadores</div><h4>Rabanada, Zona Sul, Natal e Piratininga</h4>{ul(['Rabanada: influs recebendo e falando da Pizza de Rabanada','Zona Sul 360: 10 influenciadores em permuta nos stories e 2 pagos no feed/collab','Natal Coca-Cola: 10 influenciadores falando da campanha ao longo do mês','Piratininga: 10 influs validados pela franqueada até 20/12'])}</div>
<div class="card"><div class="when">Tráfego</div><h4>Criativos do mês</h4>{ul(['Rabanada: topo, meio e fundo','Copacabana: topo, meio e fundo (+24 criativos)','Lapa: topo, meio e fundo','Réveillon Araruama: 5 Reels de topo + 3 estáticos, pra aquecer o público e preparar o meio e o fundo, feitos pela agência que cuida do tráfego de Araruama','Piratininga: topo a partir de 10/12 (a confirmar), LP já pronta'])}</div>
<div class="card"><div class="when">Ações</div><h4>Loja e cardápio</h4>{ul(['Banner de Natal com a Coca no cardápio próprio em 10/12','Aniversários: top 3 clientes de cada loja ganham uma Pizza Pequena de Rabanada ou outro sabor, custo a confirmar (16 Niterói, 17 Copa, 26 São Gonçalo e 28/12 Cabo Frio) '+chip('tbd'),'Natal, Réveillon e horários agendados até 21/12','Zona Sul: ativação de parceiros e influenciadores, academias, escolas e universidades perto de Copa'])}</div>
<div class="card"><div class="when">Eventos</div><h4>Datas da casa</h4>{ul(['16/12 · Aniversário Unidade Niterói, 3 anos','17/12 · Aniversário Unidade Copacabana, 2 anos','26/12 · Aniversário Unidade São Gonçalo, 4 anos','28/12 · Aniversário Unidade Cabo Frio, 5 anos','24/12 · lojas fechadas, menos a Lapa','31/12 · lojas fechadas, menos o Réveillon de Araruama','31/12 · Réveillon Araruama, com reserva','15/01 · inauguração de Piratininga (possível, era 08/01)'])}</div>
<div class="card"><div class="when">Evento · 31/12</div><h4>Réveillon Araruama</h4>{ul(['Sem open bar: água, suco e refri inclusos, bebida alcoólica à parte','Ingresso de R$ 200 a R$ 300, salão e varanda, precificação em aguardo '+chip('tbd'),'Das 21h às 2h, com a mesa de lançamento da ØLV SUSHI','Anúncios de topo já rodando, e o direcionamento de meio e fundo com a agência do Erick já está sendo feito'])}</div>
</div></section>

<section class="sec"><h2>ØLV SUSHI</h2><p class="sub">A marca de sushi da Øliver's, classe B, lança no Réveillon de Araruama e começa a operar em janeiro.</p>
<div class="grid">
<div class="card"><div class="when">Identidade</div><h4>Identidade visual em andamento</h4>{ul(['Instagram próprio criado quando a marca estiver pronta'])}</div>
<div class="card"><div class="when">Cardápio</div><h4>Fotos em 16/12</h4>{ul(['Sessão de fotos do cardápio','A fechar: horário, locais e detalhes da captação '+chip('tbd')])}</div>
<div class="card hl"><div class="when">Lançamento · 31/12</div><h4>Mesa no Réveillon de Araruama</h4>{ul(['Display com QR pra cadastro, com presente pra quem se cadastrar','Landing page no estilo das que fazemos pra captação de leads nas inaugurações, com produto de presente','A ideia é essa, a confirmar '+chip('tbd'),'Operação a partir de janeiro de 2027'])}</div>
</div></section>
<section class="sec" style="padding-bottom:56px"><h2>Cronograma</h2><p class="sub">Dezembro da Øliver's, por data.</p>
{timeline(CAL_OLV)}
<details class="fd"><summary>Feed de dezembro · um post por dia (fechado em 04/12)</summary>{feed_html}<p class="src">Peças novas aguardam aprovação da Manu. O dia 28 fica reservado pra trend da semana. Engajado do Mês de Natal ainda sem data.</p></details>
</section>
</div></div>

<!-- ================= TEMAKERIA ================= -->
<section class="tmk" id="temakeria"><div class="wrap brandhead">
<img src="img/tmk-badge.png" alt="Temakeria Universitária">
<div class="tag">Temakeria Universitária · campanha de dezembro</div>
<h2>Natal com <span>temaki</span></h2>
<p class="n2">Até no Natal, o pedido é temaki.</p>
<p class="pill">Seu Natal pede temaki</p>
<p style="max-width:62ch;opacity:.85;margin:0">Perto do Natal, a vontade de comida japonesa cai e a ceia toma conta. Em dezembro a Temakeria vai na contramão: começa com o Mini SushiTone e SG abrindo aos domingos, passa pela contagem pra pedir antes da folga e termina na primeira refeição de 2027.</p>
<div class="owner">Analista: Emeric · revisão: Manu · nome de trabalho, a Manu valida · <a href="https://dev-seven7.github.io/tmk-painel/dezembro-26/" target="_blank" rel="noopener">link completo da marca →</a></div>
</div>
<div class="wrap">
<section class="sec"><h2>Produto de <em>Natal</em></h2><p class="sub">A novidade do mês nas duas lojas.</p>
<div class="prods">
<figure><img src="img/sushitone.jpg" alt="Mini SushiTone" loading="lazy"><figcaption><b>Mini SushiTone</b>R$ 31,90, a partir de 04/12, em São Gonçalo e Araruama.</figcaption></figure>
</div></section>
<section class="sec"><h2>Arco <em>narrativo</em></h2><p class="sub">Uma história só: da novidade na mesa até a primeira refeição de 2027.</p>
<div class="arc">
<div class="card"><div class="when">Ato 1 · 01 a 13/12</div><h4>A novidade chegou</h4><p><i>"O Mini SushiTone chegou."</i></p>{ul(['Mini SushiTone no cardápio das duas lojas (04/12)','Influenciadores recebendo e falando da novidade','SG aberta aos domingos + comunicação atualizada no Instagram e no Google','Conteúdos pra aumento de alcance e engajamento','Collabs De SG pro Mundo e Nit Dicas'])}</div>
<div class="card hl"><div class="when">Ato 2 · 14 a 25/12</div><h4>Seu Natal pede temaki</h4>{ul(['Prova social do Mini SushiTone','O 13º no bolso (18/12)','Conteúdos gerando desejo e trazendo a ceia alternativa de Natal com a Temakeria'])}</div>
<div class="card"><div class="when">Ato 3 · 26/12 a 01/01</div><h4>A virada</h4><p><i>"Qual vai ser sua primeira refeição de 2027?"</i></p>{ul(['Depois da ceia, o sábado pede temaki','Os lançamentos do ano no cardápio','31/12 fechado e Feliz Ano Novo','Primeira refeição de 2027 (01/01)'])}</div>
</div></section>
<section class="sec"><h2>O que <em>pendura</em> na campanha</h2><p class="sub">Produto, collabs, cupom, metas e loja.</p>
<div class="grid">
<div class="card hl"><div class="when">Produto</div><h4>Mini SushiTone</h4>{ul(['A novidade que todo mundo quer provar, R$ 31,90, nas duas lojas','Combinados e combos de indicação e desejo pra época natalina, ceia alternativa: os combos reúnem a galera, especialmente nas confras de fim de ano'])}</div>
<div class="card"><div class="when">Publis do mês · dois influenciadores, dois papéis</div><h4>Quem prova conta</h4>{ul(['De SG pro Mundo · 13/12: primeira mordida no Mini SushiTone, depois os combos de fim de ano. Mira compartilhamentos e seguidores','Nit Dicas · data a confirmar: apresentação da marca pra quem não conhece (público de SG e Niterói). Mira seguidores e alcance','Parceiras de Araruama e SG falando do SushiTone desde 01/12 (organicamente, por permuta)'])}</div>
<div class="card"><div class="when">Cupom · sugestão</div><h4>Cupom especial de Natal</h4>{ul(['Pra rodar em 25/12, com SG aberta o dia todo e Araruama a partir das 18h, quando a ceia já cansou','Valor viável pra estimular os pedidos no Natal, a confirmar com estratégia '+chip('tbd')])}</div>
<div class="card"><div class="when">Loja · festas</div><h4>Horários</h4>{ul(['Todo dia das 11h45 às 23h','SG aos domingos a partir de 06/12','24 e 31/12 fechadas: só story de comunicado','25/12: SG no horário normal, o dia todo; Araruama só à noite, a partir das 18h','01/01: horário normal nas duas lojas'])}</div>
</div></section>
<section class="sec" style="padding-bottom:56px"><h2><em>Cronograma</em></h2><p class="sub">Dezembro da Temakeria, por data.</p>
{timeline(CAL_TMK)}
</section>
</div></section>

<!-- ================= OGRO ================= -->
<section class="ogr" id="ogro"><div class="wrap brandhead">
<img src="img/ogro.svg" alt="Ogro Steaks" style="height:clamp(40px,6vw,64px)">
<div class="tag">Ogro Steaks · campanha de dezembro</div>
<h2><span>Natal</span><br>de Ogro</h2>
<div class="hand">O Natal de quem sabe o que é bom.</div>
<p style="max-width:62ch;opacity:.85;margin:14px 0 0">2026 já deu. No Natal, o Ogro não dá desconto: dá presente. Pra você, de um ogro: Ogro Bells + batata Farm Frites.</p>
<div class="owner">Analista: Victor · revisão: Manu · <a href="https://dev-seven7.github.io/caderno-victorpob/dezembro-26/" target="_blank" rel="noopener">link completo da marca →</a></div>
</div></section>

<div class="ogr-body"><div class="wrap">
<section class="sec"><h2>Produto de Natal</h2><p class="sub">O presente do mês nas 14 lojas.</p>
<div class="prods">
<figure><img src="img/ogro-bells.jpg" alt="Ogro Bells" loading="lazy"><figcaption><b>Ogro Bells</b>No ar de 01 a 31/12, com banner nas 14 lojas.</figcaption></figure>
</div></section>
<section class="sec"><h2>O mês em três atos</h2><p class="sub">Do presente que chega até a virada.</p>
<div class="arc">
<div class="card"><div class="when">01 a 06/12</div><h4>Chegou o presente</h4><p>Ogro Bells no ar nas 14 lojas. São Gonçalo inaugura em 04/12.</p></div>
<div class="card hl"><div class="when">07 a 24/12</div><h4>De um ogro pra outro</h4><p>Bells com batata de presente. O cliente passa a presentear também.</p></div>
<div class="card"><div class="when">25 a 31/12</div><h4>Já deu por 2026</h4><p>Natal, sobra da ceia (SEMPASSAS) e a virada.</p></div>
</div></section>

<section class="sec"><h2>Farm Frites · dois caminhos</h2><p class="sub">Na reunião de marketing de 02/12, o Mathias trouxe de sugestão o parceiro Farm Frites pra viabilizarmos algo, entendendo o valor que ainda temos com eles pra este ano de 2026. Trouxemos duas propostas pra entender se existe um caminho viável com ela neste fim de ano. Verba a confirmar.</p>
<div class="prop">
<div class="card"><div class="when">A · 10 a 20/12</div><h4>Batata de presente</h4>{ul(['Pediu o Bells, ganha a batata no lacre de presente','Estimativa de até 1.200 pedidos com a batata de presente (a confirmar)','32% da verba em anúncio','Melhor se a Farm Frites pagar em batata'])}</div>
<div class="card"><div class="when">B · dezembro todo</div><h4>Combo de Natal</h4>{ul(['Combo Bells + batata, com a marca no nome do combo nos três canais','60% da verba em anúncio','Melhor se a verba vier em dinheiro'])}</div>
</div>
<div class="reco"><b>Recomendação:</b> se a verba vier em produto, A. Se vier em dinheiro, B. O Christmas Ticket roda com ou sem a Farm Frites: se a parceria fechar, ela assina o cartão.</div>
</section>

<section class="sec"><h2>São Gonçalo · primeiros dias</h2><p class="sub">Inauguração em sex 04/12, só delivery, e o fim de semana até 06/12. Leitura do Victor de 07/12.</p>
<div class="grid">
<div class="card hl"><div class="when">Pedidos</div><h4>5x a melhor inauguração do Ogro</h4>{ul(['A maior demanda da história da marca','55% dos pedidos de sexta a domingo vieram na sexta','Na sexta, 67% dos pedidos chegaram pelo Cardápio Digital'])}</div>
<div class="card"><div class="when">Redes · 8 posts de SG</div><h4>128.780 visualizações</h4>{ul(['3.227 interações e 584 comentários (301 no sorteio)','1.188 seguidores novos','"São Gonçalo, é hoje": 21 mil views e 521 seguidores'])}</div>
</div></section>

<section class="sec"><h2>O que pendura na campanha</h2><p class="sub">Cupons, ações e influenciadores do mês.</p>
<div class="grid">
<div class="card hl"><div class="when">Cupom · a partir de 14/12</div><h4>Christmas Ticket do Ogro</h4>{ul(['Cartão de Natal dentro do pedido, com cupom NATALOGRO pro próximo pedido','R$ 30 ou R$ 50, pedido mínimo e validade com a Alline','Tiragem limitada de 1.000 cartões, pra gerar escassez e desejo de pedir no Natal','1.000 cartões em 10 × 18 cm: R$ 360','Divididos pelo peso de cada loja nos pedidos','Começa em 14/12, com tempo pra imprimir e distribuir nas 14 lojas','A definir com a operação: como os tickets chegam nas unidades e com quem falar','Se fechar com a Farm Frites, o ticket é assinado por ela, como o da '+OLVN+' com a Coca-Cola'])}<div class="tkimgs"><img src="img/christmas-ticket-ogro-frente.jpg" alt="Christmas Ticket da Ogro, frente" loading="lazy"><img src="img/christmas-ticket-ogro-verso.jpg" alt="Christmas Ticket da Ogro, verso com cupom NATALOGRO" loading="lazy"></div></div>
<div class="card"><div class="when">Cupons</div><h4>Do mês</h4>{ul(['OGROSG · 20% em SG','OGRO10 · impressos de SG','MCMANIS · LP de SG','Nome + 10 · influs de SG','SEMPASSAS · 26 a 28/12','Teto de 10%, cupom nunca no vídeo'])}</div>
<div class="card"><div class="when">Ações · 10 a 23/12</div><h4>Pra o público entrar</h4>{ul(['<b>Amigo Ogro</b> (11 a 23/12): o público marca nos comentários quem merece um Ogro de Natal e conta por quê; o Jimmy escolhe 20 histórias e o presente chega na porta do amigo (proposta)','<b>Natal da Firma</b> (10 a 23/12): proposta de ativação de oferta no cardápio, a aprovar com a Alline. Combo especial pra pedidos de grupo, com 5 burgers ou mais, em Copacabana e Botafogo, leva batata família. Estratégia pra elevar o ticket onde novembro ficou abaixo da meta','Se for o caso, um cupom como complemento da campanha','<b>Anúncios pra pedidos de grupo:</b> criativos e conteúdos em ads pras confraternizações de fim de ano, o Réveillon e o pós-trabalho com a galera'])}</div>
<div class="card"><div class="when">Influenciadores</div><h4>SG, Bells e Natal</h4>{ul(['10 influenciadores na campanha da Ogro SG (ainda recebendo)','Influenciadores pra divulgação do Ogro Bells','Influenciadores pra divulgação da campanha de Natal, com o ticket e a Farm Frites (proposta)'])}</div>
<div class="card"><div class="when">Tráfego</div><h4>Funil nas 14 lojas</h4>{ul(['<b>Topo:</b> posts que já deram certo no @ogro.steaks + criativos de descoberta e reconhecimento','<b>Meio:</b> o Jimmy entregando o presente, o Ogro Bells e outros conteúdos de consideração pra quem já engajou','<b>Fundo:</b> criativos de conversão pra São Gonçalo e pras demais unidades, com desejo e pedido neste fim de ano','<b>Fundo:</b> fortalecimento do lançamento de Natal do Ogro Bells','<b>Fundo:</b> pedidos de grupo: confras de fim de ano, Réveillon e pós-trabalho','<b>Fundo:</b> campanha de Natal (ticket ou Farm Frites, proposta) e pós-inauguração de SG'])}</div>
</div></section>

<section class="sec" style="padding-bottom:56px"><h2>Cronograma</h2><p class="sub">Dezembro da Ogro, por data.</p>
{timeline(CAL_OGR)}
</section>
</div></div>

<section class="decide" id="decidir"><div class="wrap sec" style="padding-bottom:48px">
<div class="eyebrow" style="color:#9a948c">Depois das três marcas, pra sair da reunião com resposta</div>
<h2>Pra decidir</h2>
<div class="dgrid">
<div class="d-ogr"><p class="tgs"><i class="tg b-ogr">Ogro</i></p><b>Farm Frites</b><span>Caminho A (batata de presente) ou B (combo de Natal). Depende de a verba vir em produto ou em dinheiro. O Christmas Ticket roda com ou sem eles.</span></div>
<div class="d-ogr"><p class="tgs"><i class="tg b-ogr">Ogro</i></p><b>Tickets da Ogro</b><span>Tiragem fechada: 1.000 cartões por R$ 360. Falta definir como chegam às 14 unidades: com quem falar na operação.</span></div>
<div class="d-ogr"><p class="tgs"><i class="tg b-ogr">Ogro</i></p><b>Natal da Firma</b><span>Aprovar com a Alline o combo pra pedidos de grupo em Copacabana e Botafogo e, se for o caso, um cupom como complemento.</span></div>
<div class="d-ogr"><p class="tgs"><i class="tg b-ogr">Ogro</i></p><b>Regiões em atenção</b><span>Proposta de R$ 1.680 em Meta Ads de 10 a 23/12, fora dos R$ 9.000: R$ 40/dia em Copacabana, R$ 30 em Macaé, R$ 30 em Araruama e R$ 20 na Ilha. Antes de ligar: corrigir o horário de Copacabana e Botafogo no site, tirar o Halloween da vitrine do Cardápio Digital e ter o ok de cada loja sobre quantos pedidos aguenta.</span></div>
<div class="d-olv"><p class="tgs"><i class="tg b-olv">Øliver&#39;s</i></p><b>Réveillon Araruama</b><span>Precificação do ingresso (R$ 200 a R$ 300) e custo por pessoa da operação.</span></div>
<div class="d-olv"><p class="tgs"><i class="tg b-olv">Øliver&#39;s</i></p><b>ØLV SUSHI</b><span>Presente pra quem se cadastrar no QR do Réveillon e a landing page de captação. Sessão de fotos de 16/12: horário, locais e detalhes da captação.</span></div>
<div class="d-all"><p class="tgs"><i class="tg b-ogr">Ogro</i><i class="tg b-tmk">Temakeria</i></p><b>Valores dos cupons</b><span>NATALOGRO (R$ 30 ou R$ 50) e o cupom de Natal da Temakeria. Com a Alline.</span></div>
<div class="d-all"><p class="tgs"><i class="tg b-rob">Grupo ROB</i></p><b>Inaugurações: atendimento no pico</b><span>Na Ogro SG, de sexta a domingo, 10% dos pedidos foram cancelados (22% no sábado) e 28 clientes reclamaram no direct: espera acima de 1 hora, lanche frio e site mostrando a loja fechada. Foram 55 conversas no direct, 81 comentários respondidos e 25 compensações enviadas. Pra decidir: um canal que responda no pico (WhatsApp ou telefone da loja) e pausar o Cardápio Digital quando a fila passar do que a cozinha entrega. Já vale pra Piratininga em 15/01.</span></div>
<div class="d-all"><p class="tgs"><i class="tg b-rob">Grupo ROB</i></p><b>Verba de mídia de dezembro</b><span>Quanto cada marca investe no mês, por canal. Ligado à conta do fundo de funil (Mathias, Matheus e financeiro).</span></div>
</div>
</div></section>

<!-- ================= ALLINE ================= -->
<section class="alline" id="alline"><div class="wrap sec" style="padding-bottom:56px">
<div class="eyebrow" style="color:var(--mute)">Pro calendário unificado no Data</div>
<h2>Calendário pra Alline</h2>
<p class="sub">As ações-chave de dezembro das três marcas, cada cor uma marca. Ação com período aparece no dia em que começa.</p>
<div class="legend bl"><span><i class="sw b-olv"></i>Øliver's</span><span><i class="sw b-ogr"></i>Ogro Steaks</span><span><i class="sw b-tmk"></i>Temakeria</span><span><b>V</b> venda · <b>M</b> marketing</span></div>
{CAL_HTML}
<button class="copy" type="button">Copiar lista pra planilha</button>
</div></section>

<!-- ================= REDE ================= -->
<section class="rede" id="rede"><div class="wrap sec" style="padding-bottom:56px">
<h2>Grupo ROB · rotina com a rede</h2><p class="sub">O que vale pras três marcas.</p>
<div class="tl">
<div class="it"><span class="dt">08/12</span><span>Calendário de dezembro pra rede, uma página por marca e canal</span></div>
<div class="it"><span class="dt">a confirmar</span><span>Verba de mídia de dezembro por marca</span></div>
<div class="it"><span class="dt">toda segunda</span><span>Investido por unidade e por canal pro João</span></div>
<div class="it"><span class="dt">09 a 20/12</span><span>Manual do marketing pro cérebro do grupo</span></div>
<div class="it"><span class="dt">até 21/12</span><span>Tudo de marketing entregue e agendado</span></div>
<div class="it"><span class="dt">20 a 23/12</span><span>Planejamento de janeiro pra rede</span></div>
<div class="it"><span class="dt">até 08/01</span><span>Fechamento de dezembro pra rede</span></div>
</div>
</div></section>

<footer><div class="wrap">Marketing Grupo ROB · dezembro de 2026 · fontes: link de dezembro da Øliver's (Duda), link de dezembro da Temakeria (Emeric), cadernos de dezembro e geral da Ogro (Victor, leitura de 07/12), relatório de novembro de 01/12, reports semanais da Ghost de 30/11 a 06/12 e reunião de marketing de 02/12.</div></footer>
<script>
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{
  const t0=b.dataset.t0||(b.dataset.t0=b.textContent);const rows=['Data\\tMarca\\tAção\\tTipo\\tCanal\\tStatus'].concat([...document.querySelectorAll('#lista li')].map(l=>l.dataset.row)).join('\\n');
  try{{await navigator.clipboard.writeText(rows);b.textContent='Copiado';b.classList.add('done');setTimeout(()=>{{b.textContent=b.dataset.t0;b.classList.remove('done')}},1800)}}catch(e){{b.textContent='Selecione a tabela e copie'}}
}}));
</script>
</body>
</html>
"""
open(OUT, 'w').write(html_out)
print('ok', len(html_out))
