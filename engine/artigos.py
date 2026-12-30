"""Articles: long texts published first on nowhawk.com, with the LinkedIn and YouTube versions linked back.

Each article is a dict in ARTIGOS; the text is the approved one, word for word. build_all() writes /artigos/ and one
page per article, and returns sitemap rows plus the urls that are new today (for IndexNow)."""
from datetime import date, datetime
from urllib.parse import quote

import capa
import pecas
from divulgacoes import page, crumbs, esc, SITE

DOC = {'url': 'https://youtu.be/LjzhA3D0P4c', 'id': 'LjzhA3D0P4c', 'thumb': SITE + 'assets/documentario-2026.jpg', 'img': 'documentario-2026.jpg',
       'name': 'Guerras, IA e terras raras: o que 2026 deixa para os negócios em 2027', 'duration': '9:39',
       'alt': '3 objetos explicam 2026. Documentário do NowHawk no YouTube', 'legenda': 'Assista ao documentário no YouTube'}

INTELIGENCIA = {
    'slug': 'o-alerta-e-a-decisao-inteligencia-de-estado',
    'title': 'O alerta e a decisão: o que as empresas podem aprender com a inteligência de Estado',
    'h1': ('<span>O alerta e a decisão:</span> <span>o que as empresas podem&nbsp;aprender <br class="d">com a inteligência de&nbsp;Estado</span>'),  # line breaks
    'aba': 'O alerta e a decisão: empresas e inteligência de Estado',  # shorter, for the browser tab and Google
    'desc': ('Inteligência e contrainteligência são funções de Estado com efeito direto nas empresas. O que o relatório da Abin '
             'para 2027 e 2028 indica a quem decide.'),
    'lead': 'O relatório da Abin para 2027 e 2028 trata de crime organizado, tarifas, minerais e clima. São assuntos de Estado com efeito direto nas empresas.',
    'published': '2026-12-28', 'modified': '2026-12-28', 'assinado': True, 'leitura': 5, 'capa': 'tenorio-rocha-480.webp',
    'og': 'artigo-inteligencia-de-estado.jpg',
    'about': ['inteligência de Estado', 'contrainteligência', 'Abin', 'risco geopolítico para empresas', 'espionagem industrial'],
    'cites': [('Abin, Desafios de Inteligência 2027-2028', 'https://repositorio.enap.gov.br/items/ca259be5-3225-4b7f-8b9d-13a42d946560'),
              ('Lei nº 9.883, de 1999', 'https://www.planalto.gov.br/ccivil_03/leis/l9883.htm'),
              ('Industrial Espionage and Productivity, American Economic Review', 'https://www.aeaweb.org/articles?id=10.1257/aer.20171732'),
              ('The cost of espionage, Australian Institute of Criminology', 'https://www.aic.gov.au/publications/special/special-21'),
              ('Regulamento da União Europeia contra o desmatamento', 'https://green-forum.ec.europa.eu/deforestation-regulation-implementation_en'),
              ('Why Intelligence Failures Are Inevitable, World Politics', 'https://doi.org/10.2307/2009967')],
    'body': """%ASSINATURA%
<p>Em 30 de dezembro de 2026, a União Europeia passa a exigir que café, soja, cacau, carne, madeira, borracha e óleo de palma venham de áreas que não foram desmatadas depois de 2020. A <a href="https://green-forum.ec.europa.eu/deforestation-regulation-implementation_en" rel="noopener">exigência</a> vale primeiro para empresas médias e grandes e, em junho de 2027, alcança a maioria das pequenas. Para quem exporta, a data já é conhecida. O que merece atenção é vê-la em um relatório da Abin, a Agência Brasileira de Inteligência, publicado no início de dezembro e aberto à consulta pública.</p>
<p>Uma norma comercial em um documento de inteligência ajuda a entender o tema deste artigo. A expressão “inteligência de Estado” costuma ser associada a segredo e segurança nacional. Vários pontos do relatório, porém, tratam de preço, crédito, fornecimento e acesso a mercados. Para quem dirige um negócio, a pergunta é o que fazer com esse alerta antes que ele vire custo.</p>
<h2>Conhecer antes e proteger o que se sabe</h2>
<p>A <a href="https://www.planalto.gov.br/ccivil_03/leis/l9883.htm" rel="noopener">lei que criou a Abin</a>, de 1999, separa duas atividades. A inteligência obtém e analisa informações para apoiar as decisões do governo e a segurança da sociedade. A contrainteligência neutraliza a ação de inteligência adversa. Em uma empresa, a primeira equivale a reduzir a incerteza de quem decide. A segunda, a proteger o conhecimento que sustenta a sua posição no mercado.</p>
<p>A contrainteligência costuma receber menos atenção, e há estudos sobre o que isso custa. Os economistas Albrecht Glitz e Erik Meyersson examinaram arquivos da Stasi, a polícia secreta da antiga Alemanha Oriental, para calcular o efeito da espionagem industrial contra o lado ocidental entre 1970 e 1989. O trabalho, publicado na <a href="https://www.aeaweb.org/articles?id=10.1257/aer.20171732" rel="noopener">American Economic Review</a>, estima que, sem as informações obtidas dessa forma, a produtividade da Alemanha Oriental em relação à da vizinha teria sido 13,3% menor no fim da Guerra Fria. Parte desse avanço veio, portanto, de pesquisa paga por empresas ocidentais.</p>
<p>Na Austrália, o <a href="https://www.aic.gov.au/publications/special/special-21" rel="noopener">Instituto de Criminologia</a> estimou em 2,5 bilhões de dólares australianos, em um ano, o custo do roubo de propriedade intelectual e de segredos comerciais.</p>
<h2>O que a Abin acompanha para 2027 e 2028</h2>
<p>O relatório Desafios de Inteligência tem cerca de 160 páginas e, nesta edição, considera um horizonte de dois anos. São seis temas: inteligência artificial, tecnologia do governo, terras raras, crime organizado, radicalização na internet e desastres ambientais. Quatro pontos têm consequência mais imediata para os negócios.</p>
<p class="pb"><a class="bt" href="https://repositorio.enap.gov.br/items/ca259be5-3225-4b7f-8b9d-13a42d946560" rel="noopener">Abrir o relatório da Abin</a></p>
<h3>Crime organizado</h3>
<p>Segundo a Abin, as facções avançaram sobre mercados legais e prejudicam a concorrência na economia formal. Cobram taxas sob ameaça e recorrem a fraudes em licitações municipais para lavar dinheiro. Em junho, os Estados Unidos incluíram o PCC e o Comando Vermelho na lista de organizações terroristas estrangeiras, e o relatório aponta risco de sanções financeiras americanas contra instituições brasileiras. A agência espera um efeito localizado, sem contágio do sistema. Para as empresas, a verificação de clientes, fornecedores e sócios ganha outro peso.</p>
<h3>Comércio com os Estados Unidos</h3>
<p>O relatório registra a tarifa adicional de 25% que os Estados Unidos aplicam, <a href="https://agro.insper.edu.br/midia/artigos/eua-confirmam-tarifa-de-25-sobre-produtos-brasileiros" rel="noopener">desde julho</a>, a parte dos produtos brasileiros. A maioria das exportações do agronegócio ficou isenta. A investigação que levou à tarifa incluiu até o Pix, o que mostra como um meio de pagamento doméstico pode entrar em uma disputa comercial.</p>
<h3>Terras raras</h3>
<p>O Brasil tem cerca de 15% das reservas mundiais e respondeu por 0,51% da produção em 2025. A China faz 91% do refino das terras raras usadas em ímãs, presentes em carros elétricos, turbinas eólicas e celulares. Ter a reserva, portanto, não assegura o fornecimento. Quem depende de motores e eletrônicos importados fica exposto a decisões tomadas em outro país. O NowHawk tratou do assunto <a href="/artigos/guerras-ia-e-terras-raras-2026/">em outro artigo</a>.</p>
<h3>Clima</h3>
<p>O El Niño deve se estender até o início de 2027 e pressiona safras, reservatórios, logística e infraestrutura. Para as empresas, o efeito tende a aparecer no custo de alimentos, energia e frete.</p>
<h2>Os limites do alerta</h2>
<p>É comum supor que um país com inteligência forte prevê o problema e, por isso, o evita. A história recente mostra que prever não basta.</p>
<p>Entre o fim de 2021 e fevereiro de 2022, o governo americano divulgou o que sabia sobre os planos da Rússia e <a href="https://wjla.com/news/nation-world/us-intel-predicted-russias-invasion-plans-did-it-matter" rel="noopener">alertou várias vezes para a invasão da Ucrânia</a>. A avaliação estava correta. A guerra aconteceu mesmo assim.</p>
<p>O cientista político Richard Betts havia descrito o problema <a href="https://doi.org/10.2307/2009967" rel="noopener">em 1978</a>. Para ele, as grandes falhas de inteligência se originam menos em quem coleta e analisa e mais em quem recebe o alerta e precisa decidir. A própria Abin registra que o relatório não pretende produzir cenários.</p>
<p class="tese"><span>A boa inteligência compra tempo.</span> <span>O resultado depende do que se faz com ele.</span></p>
<p>Para uma empresa, a aplicação é direta: acompanhar a fonte primária, medir o que cada fato altera em custo, prazo, cliente ou regra e proteger a informação que sustenta o negócio.</p>
<p>A regra europeia ilustra o ponto. Foi aprovada em 2023 e adiada duas vezes. A empresa que a acompanhou desde então teve três anos para rever contratos, fornecedores e rastreabilidade. A que tomou conhecimento dela em dezembro de 2026 teve dias.</p>
<p class="fts"><b>Fontes:</b> <a href="https://repositorio.enap.gov.br/items/ca259be5-3225-4b7f-8b9d-13a42d946560" rel="noopener">Abin, Desafios de Inteligência 2027-2028</a>; <a href="https://www.planalto.gov.br/ccivil_03/leis/l9883.htm" rel="noopener">Lei nº 9.883, de 1999</a>; <a href="https://green-forum.ec.europa.eu/deforestation-regulation-implementation_en" rel="noopener">União Europeia</a>; <a href="https://agro.insper.edu.br/midia/artigos/eua-confirmam-tarifa-de-25-sobre-produtos-brasileiros" rel="noopener">Insper Agro Global</a>; <a href="https://www.aeaweb.org/articles?id=10.1257/aer.20171732" rel="noopener">Glitz e Meyersson, American Economic Review, 2020</a>; <a href="https://www.aic.gov.au/publications/special/special-21" rel="noopener">Australian Institute of Criminology, 2025</a>; <a href="https://wjla.com/news/nation-world/us-intel-predicted-russias-invasion-plans-did-it-matter" rel="noopener">Associated Press, 2022</a>; <a href="https://doi.org/10.2307/2009967" rel="noopener">Betts, World Politics, 1978</a>.</p>
<p class="src2">Informação e análise, não recomendação de investimento.</p>""",
}

ARTIGOS = [INTELIGENCIA, {
    'slug': 'guerras-ia-e-terras-raras-2026',
    'title': 'Guerras, IA e terras raras: o que 2026 deixa para os negócios em 2027',
    'aba': 'Guerras, IA e terras raras: o que fica para 2027',  # shorter, for the browser tab and Google
    'desc': ('Três objetos explicam 2026: um navio, um chip e um ímã. Os três gargalos do ano, o que cada um muda em 9 setores e as datas de 2027 '
             'que merecem atenção.'),
    'published': '2026-12-22', 'modified': '2026-12-22', 'filme': DOC, 'capa': 'artigo-navio.webp',
    'about': ['Estreito de Ormuz', 'terras raras', 'inteligência artificial', 'chips', 'economia brasileira em 2027'],
    'cites': [('Documentário no YouTube', 'https://youtu.be/LjzhA3D0P4c')],
    'body': """%FILME%
<p>Três objetos explicam 2026 e ajudam a ler o que vem em 2027: um navio, na boca de um estreito, um chip, menor que uma unha, um ímã, feito de metais que pouca gente sabe pronunciar.</p>
<p>Cada um é um gargalo. E quem controla um gargalo dita o ritmo de todo o resto.</p>
<section class="sec" aria-labelledby="d1"><h2 id="d1">O estreito</h2>
<p>Comece pelo mar. Pelo Estreito de Ormuz passam cerca de 20 milhões de barris de petróleo por dia. É um em cada quatro barris que o mundo transporta por navio.</p>
<p>No fim de fevereiro de 2026, a guerra entre Estados Unidos, Israel e Irã transformou essa passagem num corredor de risco. O tráfego parou, voltou aos poucos e não voltou ao normal. A Agência Internacional de Energia chamou o choque de a maior interrupção de oferta da história do mercado de petróleo.</p>
<p>No pico, em abril, o barril chegou a custar mais de 60% acima do nível de antes da guerra. Em dezembro, os ataques voltaram a crescer. Só no dia 16, até oito petroleiros foram alvo.</p>
<p>Ormuz não está sozinho. No Mar Vermelho, armadores desviam rotas pelo sul da África. No Mar Negro, a guerra na Ucrânia chegou aos navios comerciais.</p>
<p>O efeito se repete: viagem mais longa, seguro mais caro, prazo incerto. Em março, o seguro de guerra para entrar no Golfo chegou a 1% do valor do navio, renovado a cada sete dias.</p>
<p>E o Brasil, que produz petróleo, ainda depende de diesel importado. No começo de 2026, quase 30% do diesel ofertado no país vinha de fora.</p></section>
<section class="sec" aria-labelledby="d2"><h2 id="d2">O chip</h2>
<p>O segundo gargalo cabe na ponta do dedo. A inteligência artificial virou a maior obra de infraestrutura do planeta. Amazon, Alphabet, Microsoft e Meta indicam investir mais de 720 bilhões de dólares em 2026, cerca de 75% a mais que no ano anterior. A maior parte vai para data centers e chips.</p>
<p>Pela projeção da Agência Internacional de Energia, o consumo de eletricidade dos data centers quase dobra até 2030 e passa do que o Japão inteiro consome hoje.</p>
<p>E o chip mais avançado virou assunto de Estado. Em Washington, um pacote de regras para apertar a venda de chips e de máquinas de fabricação para a China entrou no projeto de defesa. Em dezembro, a Câmara rejeitou o texto, e a discussão ficou para 2027. Pequim já avisou que vai retaliar se as regras passarem.</p>
<p>O Brasil entra na disputa pela porta da energia e da regra. O país fechou o primeiro semestre com 706 megawatts em data centers e criou o Redata, um regime tributário para atrair os próximos.</p></section>
<section class="sec" aria-labelledby="d3"><h2 id="d3">O ímã</h2>
<p>O terceiro gargalo vem da terra. Terras raras são 17 elementos químicos. Viram ímãs potentes, que estão em carros elétricos, turbinas eólicas, celulares e sistemas militares.</p>
<p>A dificuldade não é achar a rocha, é refiná-la. Em 2024, a China respondeu por 60% da mineração das terras raras usadas em ímãs, 91% do refino e 94% da produção de ímãs.</p>
<p>Desde abril de 2025, sete desses elementos só saem da China com licença. Algumas montadoras tiveram de reduzir a produção. Regras ainda mais amplas, anunciadas em outubro de 2025, estão suspensas até 10 de janeiro de 2027. Em dezembro, China e Estados Unidos disseram que vão prorrogar a trégua, sem dizer até quando.</p>
<p>O Brasil tem a segunda maior reserva do mundo, cerca de 21 milhões de toneladas, mas tem uma única mina em produção comercial, a Serra Verde, em Goiás, e nenhuma refinaria. Em 2026, a mina se uniu à americana USA Rare Earth, num negócio de 2,8 bilhões de dólares. E o país criou uma política nacional para processar esses minerais aqui.</p>
<p>Ter a rocha não basta. Conta quem domina o caminho até o ímã.</p></section>
<section class="sec" aria-labelledby="d4"><h2 id="d4">Os 9 setores</h2>
<p>Três gargalos. Agora, o que cada um muda.</p>
<p>No varejo, o gargalo chega pela etiqueta. O frete da Ásia ficou mais caro e, pior, imprevisível. A Selic está em 13,75% e o crédito segue caro. Em 2027, de olho na inflação: o mercado projeta 5,32%, ainda acima da meta.</p>
<p>Nos bancos, a guerra aparece no juro e a inteligência artificial aparece no orçamento. O Copom manteve a Selic em 13,75% na última reunião do ano. Os bancos previram investir 50,4 bilhões em tecnologia em 2026, cerca de 3 bilhões em inteligência artificial e dados, e prometem ser mais agressivos em 2027.</p>
<p>Na tecnologia, a disputa é por chip e por energia. O preço dos chips subiu e já pesa no orçamento das gigantes. O Brasil deve fechar 2026 com cerca de 840 megawatts em data centers. Em 2027, de olho em Washington: as novas regras para chips voltam à mesa.</p>
<p>Em energia, dois movimentos ao mesmo tempo. O petróleo ficou refém de Ormuz e o governo paga R$ 2,12 por litro para segurar o preço do diesel. E os data centers devem dobrar o consumo de eletricidade até 2030. Em 2027, de olho em Ormuz e no custo de segurar o diesel.</p>
<p>Na saúde, o gargalo é invisível na farmácia. O Brasil fabrica a maior parte dos remédios que vende, mas importa cerca de 95% dos princípios ativos, sobretudo da China e da Índia. Em 2027, de olho nas rotas e nos estoques.</p>
<p>Na mídia, a pergunta é quem paga pelo conteúdo que treina a inteligência artificial. O texto do marco legal em discussão na Câmara prevê remunerar autores e permitir que eles proíbam o uso das próprias obras. Em 2027, de olho em fevereiro: é quando a votação deve acontecer.</p>
<p>Na indústria, o ímã e o navio chegam juntos. Motores e equipamentos dependem de ímãs que, em 94% dos casos, saem da China. E cada desvio pelo sul da África acrescenta dias e seguro ao custo. Em 2027, de olho na nova data da trégua com a China.</p>
<p>No agro, Ormuz está dentro do saco de adubo. O Brasil importa cerca de 85% dos fertilizantes que usa. Com o Estreito fechado, a ureia nos portos brasileiros passou de cerca de 480 para mais de 700 dólares por tonelada. Em 2027, de olho no porto: é ali que começa o custo da próxima safra.</p>
<p>No setor público, 2026 foi o ano de escrever regras. Uma política para minerais críticos, com até 7 bilhões em incentivos. Um regime para data centers. E segurar o diesel custa entre 8 e 10 bilhões de reais por mês. Em 2027, de olho em como essas regras saem do papel.</p></section>
<section class="sec" aria-labelledby="d5"><h2 id="d5">As datas de 2027</h2>
<p>Um navio, um chip, um ímã. Os três atravessam a virada do ano.</p>
<p>Em 2027, três prazos pedem atenção. A trégua com a China. A pausa nas regras chinesas sobre terras raras e a trégua comercial com os Estados Unidos venceriam em 10 de janeiro. Em dezembro, os dois lados disseram que vão prorrogar, sem dizer até quando. A nova data é a primeira a acompanhar.</p>
<p>Fevereiro. A Câmara deve votar o marco legal da inteligência artificial.</p>
<p>E ao longo do ano, Washington volta a discutir as regras para chips.</p></section>
<section class="sec" aria-labelledby="d6"><h2 id="d6">Fontes</h2>
<ul class="chg">
<li><b>O estreito:</b> Agência Internacional de Energia, EIA, Seatrade Maritime, Times Brasil e CNBC, InvestNews, CQCS com Poder360, ANP.</li>
<li><b>O chip:</b> Yahoo Finance, Statista, Agência Internacional de Energia, Roll Call, The Defense Post, Lets Data Science com Axios, Global Times, Digg com resumo do POLITICO, Exame com dados da JLL, Agência Câmara.</li>
<li><b>O ímã:</b> Agência Internacional de Energia, S&amp;P Global, China Briefing, Câmara dos Deputados, Logcomex, CGEE com dados do USGS, Brasil Mineral, Planalto, SBT News.</li>
<li><b>Os setores:</b> Banco Central, Suno, A Crítica com o boletim Focus de 14 de dezembro, B3 Bora Investir, InfoMoney, Deloitte e Febraban, Eixos, Folha de Pernambuco, Futuro da Saúde com a Abiquifi, SpaceMoney, TozziniFreire, Agora São Paulo, Setcesp com a Xeneta, Notícias Agrícolas com o MDIC, CNN Brasil com a Argus, BrasilAgro.</li>
<li><b>Datas de 2027:</b> China Briefing, Al Jazeera, Agora São Paulo, Digg com resumo do POLITICO.</li>
</ul>
<p class="src2">Fontes verificadas em 21 de dezembro de 2026.</p></section>
<p class="note">Veja também o <a href="/calendario-economico/">calendário econômico de 2027</a>.</p>
<p class="src2"><i>Informação e análise, não recomendação de investimento.</i></p>""",
}, {
    'slug': 'tomada-de-decisao-na-era-do-excesso-de-informacao',
    'title': 'Tomada de decisão na era do excesso de informação',
    'desc': ('Em 1971, Herbert Simon escreveu que a riqueza de informação cria uma pobreza de atenção. '
             'Os números de Gloria Mark, Microsoft e McKinsey sobre quem decide com pouca atenção sobrando.'),
    'busca': 'Muita informação cria pobreza de atenção, escreveu Herbert Simon em 1971. Os números sobre quem decide com pouca atenção sobrando.',
    'published': '2026-12-21', 'modified': '2026-12-28', 'capa': 'artigo-falcao.webp',
    'linkedin': 'https://www.linkedin.com/pulse/tomada-de-decis%C3%A3o-na-era-do-excesso-informa%C3%A7%C3%A3o-nowhawk-nnlrf/',
    'about': ['tomada de decisão', 'excesso de informação', 'economia da atenção', 'inteligência de mercado', 'Herbert Simon'],
    'cites': [
        ('Herbert A. Simon, Designing Organizations for an Information-Rich World (1971)', None),
        ('Gloria Mark, entrevista à Universidade da Califórnia', 'https://www.universityofcalifornia.edu/news/how-sharpen-your-attention-and-meet-your-goals-2024'),
        ('Microsoft, Work Trend Index 2023: Will AI Fix Work?', 'https://www.microsoft.com/en-us/worklab/work-trend-index/will-ai-fix-work'),
        ('McKinsey, Decision making in the age of urgency (2019)', 'https://www.mckinsey.com/capabilities/people-and-organizational-performance/our-insights/decision-making-in-the-age-of-urgency'),
    ],
    'body': """<p>Em 1971, o economista Herbert Simon escreveu que a riqueza de informação cria uma pobreza de atenção. Ele estava tratando de como desenhar organizações num mundo que começava a se encher de dados. Sete anos depois, ganhou o Nobel de Economia pelos estudos sobre como as organizações tomam decisões.</p>
<p>A frase tem 55 anos e descreve bem a primeira hora do dia de quem dirige uma empresa hoje. Alertas no celular, newsletters, grupos de mensagens, relatórios de bancos e corretoras. No fim de tudo, fica a sensação de que alguma coisa importante passou batido.</p>
<p>Criamos o NowHawk por causa dessa sensação, e ela tem mais fundamento do que parece.</p>
<section class="sec" aria-labelledby="a1"><h2 id="a1">Quarenta e sete segundos</h2>
<p>A pesquisadora Gloria Mark, da Universidade da Califórnia em Irvine, mede há mais de 20 anos quanto tempo as pessoas ficam numa mesma tela antes de trocar de tarefa. No primeiro estudo, publicado em 2004, a média era de dois minutos e meio. Por volta de 2020, tinha caído para 47 segundos.</p>
<p>A Microsoft fez outra pergunta a 31 mil pessoas em 31 países, no Work Trend Index de 2023: se havia, no expediente, tempo sem interrupção para se concentrar. Para 68%, não havia.</p>
<p>Entre os gestores, a McKinsey ouviu mais de 1.200 em 2019. Eles disseram passar, em média, 37% do tempo de trabalho tomando decisões. E 61% disseram que a maior parte desse tempo é mal aproveitada.</p>
<p>Somadas, as três pesquisas mostram gente que decide muito, com pouca atenção sobrando e cercada de informação. Ninguém ali reclama de falta de notícia. O que falta é saber o que pesa: as manchetes chegam todas com a mesma urgência, e poucas mudam alguma coisa na semana de um setor específico.</p></section>
<section class="sec" aria-labelledby="a3"><h2 id="a3">O que a máquina faz e o que fica com quem decide</h2>
<p>O NowHawk trabalha com essa divisão. Programas buscam os números direto no Banco Central e no IBGE e montam cada página com a data e a fonte. A inteligência artificial ajuda a pesquisar e a escrever. Uma pessoa aprova cada artigo e cada vídeo antes de ir ao ar.</p>
<p>Algumas regras não mudam. Toda linha cita a sua fonte. Não há recomendação de compra ou venda de ativos, nem lado político.</p>
<p>Escolher o que fazer com a informação continua com quem responde pela decisão.</p></section>
<section class="sec" aria-labelledby="a4"><h2 id="a4">Saiba antes da reunião</h2>
<p>Simon escreveu aquela frase quando a informação ainda chegava em papel. Hoje ela chega no bolso, a cada minuto, e a atenção de quem decide ficou mais escassa.</p>
<p>Por isso, em <a href="/indicadores/">nowhawk.com</a>, ficam poucos números, cada um com a data e a fonte.</p></section>
<section class="sec" aria-labelledby="a5"><h2 id="a5">Fontes</h2>
<ul class="chg">
<li>Herbert A. Simon, “Designing Organizations for an Information-Rich World”, em Martin Greenberger (org.), <i>Computers, Communications, and the Public Interest</i>, Johns Hopkins Press, 1971.</li>
<li>Gloria Mark, <i>Attention Span</i> (2023), e <a href="https://www.universityofcalifornia.edu/news/how-sharpen-your-attention-and-meet-your-goals-2024" rel="noopener">entrevista à Universidade da Califórnia</a> sobre as medições de 2004 a 2020.</li>
<li>Microsoft, <a href="https://www.microsoft.com/en-us/worklab/work-trend-index/will-ai-fix-work" rel="noopener">Work Trend Index 2023: Will AI Fix Work?</a></li>
<li>McKinsey, <a href="https://www.mckinsey.com/capabilities/people-and-organizational-performance/our-insights/decision-making-in-the-age-of-urgency" rel="noopener">Decision making in the age of urgency</a> (2019).</li>
</ul></section>
<p class="src2"><i>Informação e análise, não recomendação de investimento.</i></p>""",
}]

CSS = """
main.w>p{max-width:55ch}
.by{margin:6px 0 26px;color:var(--mute);font-size:15px}
.vid{margin:24px 0 0}.vid a{display:block;border-radius:14px;overflow:hidden}
.vid img{display:block;width:100%;height:auto}
.vid figcaption{margin-top:10px;font-size:15px;color:var(--mute)}
"""


MESES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']


def data_longa(iso):
    d = date.fromisoformat(iso)
    return f'{d.day} de {MESES[d.month - 1]} de {d.year}'


def filme_html(f):
    return (f'<figure class="vid"><a href="{f["url"]}" rel="noopener">'
            f'{pecas.quadro_de_video(f["img"], "(max-width:900px) 92vw, 720px", alt=f["alt"])}</a>'
            f'<figcaption>{esc(f["legenda"])} ({f["duration"]})</figcaption></figure>')


def contraditorio(a):
    """The space at the end of every article to correct or contest a figure: the button opens an e-mail that is already filled in."""
    corpo = (f'Artigo: {a["title"]}\r\n{SITE}artigos/{a["slug"]}/\r\n\r\nTrecho ou dado que você contesta:\r\n\r\n\r\n'
             'O que estaria certo:\r\n\r\n\r\nFonte (link ou documento):\r\n\r\n\r\n'
             'Podemos publicar o seu contraponto com o seu nome? (sim ou não)\r\n')
    link = f'mailto:contato@nowhawk.com?subject={quote("Contestar ou corrigir um dado: " + a.get("aba", a["title"]))}&amp;body={quote(corpo)}'
    return ('\n<section class="ctd" aria-labelledby="ctd-t"><h2 id="ctd-t">Discorda de algum dado?</h2>'
            '<p>Este espaço é para corrigir e para contestar. Diga qual é o trecho e envie a fonte. A resposta chega em até 3 dias úteis.</p>'
            '<p>Erro confirmado é corrigido e fica registrado. Contraponto com fonte pode ser publicado nesta página, com o nome de quem enviou, se a pessoa autorizar.</p>'
            f'<div class="ctd-a"><a class="ctd-b" href="{link}">Contestar ou corrigir</a><a class="ctd-l" href="/correcoes/">Ver como funciona</a></div>'
            '<p class="ctd-e">Se o botão não abrir o seu e-mail, escreva para <b>contato@nowhawk.com</b>.</p></section>')


CSS_CTD = """
.w .ctd{margin:44px 0 0;padding:clamp(28px,3.4vw,36px) 31px;border:1px solid var(--co);border-radius:22px}.w .ctd h2{font:400 clamp(30px,3vw,36px)/1.1 var(--serif);letter-spacing:-.01em;color:var(--ink);margin:0}
.w .ctd p{font-size:17px;line-height:1.55;color:#1C2238;margin:14px 0 0;max-width:none}.ctd-a{display:flex;flex-wrap:wrap;align-items:center;gap:14px 26px;margin-top:24px}
.w .ctd-b{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:999px;border:2px solid var(--co);color:var(--co);font-weight:600;font-size:17px;text-decoration:none}.w .ctd-b:hover{background:var(--co);color:#fff}
.w .ctd-l{color:var(--co);font-weight:600;font-size:17px;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px;min-height:44px;display:inline-flex;align-items:center}.w .ctd .ctd-e{font-size:15px;color:var(--mute);margin-top:18px}.ctd-e b{font-weight:600;color:var(--ink);white-space:nowrap}
.w .ctd+.box{margin-top:24px!important}@media(max-width:560px){.w .ctd{padding:26px 21px}.ctd-b{width:100%}.ctd-a{justify-content:center}}
"""


def build_artigo(a, out_dir, icon_tag):
    url = f'{SITE}artigos/{a["slug"]}/'
    filme = a.get('filme')
    img = filme['thumb'] if filme else f'{SITE}assets/og-pt-5.png'
    title = pecas.titulo(a.get('aba', a['title']))
    trail = [('Início', SITE), ('Artigos', SITE + 'artigos/'), (a['title'], url)]
    cites = [{'@type': 'CreativeWork', 'name': n, **({'url': u} if u else {})} for n, u in a['cites']]
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': url + '#article', 'url': url, 'mainEntityOfPage': url, 'headline': a['title'],
         'description': a['desc'], 'inLanguage': 'pt-BR', 'datePublished': a['published'], 'dateModified': a['modified'],
         'author': pecas.ORG, 'publisher': pecas.ORG, 'isPartOf': {'@id': SITE + '#website'},
         'image': img, 'isAccessibleForFree': True,
         'about': [{'@type': 'Thing', 'name': t} for t in a['about']], 'keywords': ', '.join(a['about']),
         'citation': cites, **({'sameAs': [a['linkedin']]} if a.get('linkedin') else {}),
         'breadcrumb': {'@id': url + '#crumbs'}},
        pecas.crumbs_ld(url, trail)]}
    body = (f'{crumbs(trail)}\n<h1 class="lg">{esc(a["title"])}</h1>\n'
            f'<p class="by">NowHawk · {data_longa(a["published"])}'
            + (f' · também no <a href="{a["linkedin"]}" rel="noopener">LinkedIn</a>' if a.get('linkedin') else '') + '</p>\n'
            + (a['body'].replace('%FILME%', filme_html(filme)) if filme else a['body']) + contraditorio(a))
    h = page(title, a.get('busca', a['desc']), url, ld, icon_tag, body, kind='article')
    h = h.replace('<style>', '<style>' + CSS + CSS_CTD, 1)
    if filme:
        h = h.replace(f'{SITE}assets/og-pt-5.png', filme['thumb']).replace(
            '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">',
            '<meta property="og:image:width" content="1280">\n<meta property="og:image:height" content="720">')
    pecas.write(out_dir, f'artigos/{a["slug"]}', h)
    return url


AUTOR = {'@type': 'Person', '@id': SITE + 'quem-faz/#tenorio', 'name': 'Tenório Rocha', 'url': SITE + 'quem-faz/',
         'jobTitle': 'Diretor de Inteligência e Editor do NowHawk', 'image': SITE + 'assets/tenorio-rocha.jpg',
         'worksFor': {'@type': 'Organization', '@id': SITE + '#org', 'name': 'NowHawk', 'url': SITE}}


def build_assinado(a, out_dir, icon_tag):
    """An article signed by Tenório Rocha: his portrait opens the page and he is the author in the structured data."""
    url = f'{SITE}artigos/{a["slug"]}/'
    trail = [('Início', SITE), ('Artigos', SITE + 'artigos/'), (a['title'], url)]
    og = SITE + 'assets/' + a['og']
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': url + '#article', 'url': url, 'mainEntityOfPage': url, 'headline': a['title'],
         'description': a['desc'], 'inLanguage': 'pt-BR', 'datePublished': a['published'], 'dateModified': a['modified'],
         'author': AUTOR, 'publisher': pecas.ORG, 'isPartOf': {'@id': SITE + '#website'}, 'image': og,
         'isAccessibleForFree': True, 'about': [{'@type': 'Thing', 'name': t} for t in a['about']],
         'keywords': ', '.join(a['about']),
         'citation': [{'@type': 'CreativeWork', 'name': n, 'url': u} for n, u in a['cites']],
         'breadcrumb': {'@id': url + '#crumbs'}},
        pecas.crumbs_ld(url, trail)]}
    h = page(a.get('aba', a['title']) + ' | NowHawk', a['desc'], url, ld, icon_tag, '%CORPO%', kind='article')
    meta = f'<time datetime="{a["published"]}">{data_longa(a["published"])}</time>'
    corpo = a['body'].replace('%ASSINATURA%', capa.assinatura(meta)) + contraditorio(a)
    h = h.replace('<main class="w">\n%CORPO%', f'<main class="w art">\n<nav class="crumbs" aria-label="Você está em"><a href="/">Início</a> / '
                  f'<a href="/artigos/">Artigos</a></nav>\n<h1>{a["h1"]}</h1>\n<p class="dk">{esc(a["lead"])}</p>\n{corpo}', 1)
    h = h.replace('<style>', '<style>' + CSS, 1).replace('</style>', capa.CSS_CAPA + CSS_CTD + '</style>', 1)
    h = h.replace(f'<meta property="og:title" content="{esc(a.get("aba", a["title"]))}">', f'<meta property="og:title" content="{esc(a["title"])}">', 1)
    h = h.replace('<meta property="og:image:width"', f'<meta property="article:author" content="{SITE}quem-faz/">\n<meta property="og:image:width"', 1)
    h = h.replace('<meta name="referrer"', '<meta name="author" content="Tenório Rocha">\n<meta name="referrer"', 1)
    h = h.replace(f'{SITE}assets/og-pt-5.png', og).replace('og:image:width" content="1200"', 'og:image:width" content="1280"').replace('og:image:height" content="630"', 'og:image:height" content="720"')
    pecas.write(out_dir, f'artigos/{a["slug"]}', h)
    return url


def home_block():
    """The newest articles for the Portuguese home page: the latest one large, two more below."""
    out = []
    for i, a in enumerate(sorted(ARTIGOS, key=lambda a: a['published'], reverse=True)[:3]):
        when = f'<small>{"Tenório Rocha, " if a.get("assinado") else ""}{data_longa(a["published"])}</small>'
        if i:
            out.append(f'<a class="ar-2" href="/artigos/{a["slug"]}/"><h3>{esc(a["title"])}</h3>{when}</a>')
            continue
        foto = ('<img src="/assets/tenorio-rocha-rosto.webp" width="480" height="600" loading="lazy" alt="">' if a.get('assinado') else '')
        out.append(f'<a class="ar-1{" ft" if foto else ""}" href="/artigos/{a["slug"]}/">{foto}<div><h3>{esc(a["title"])}</h3>'
                   f'<p>{esc(a["lead"] if a.get("lead") else a["desc"])}</p>{when}</div></a>')
    return ''.join(out)


# The list: big titles beside a 4:5 picture. The picture runs from the capitals of the title to the last baseline.
CSS_HUB = """
.hub.w{max-width:1180px}.hub .lead{max-width:none}
.hb{list-style:none;margin:clamp(30px,4vw,52px) 0 clamp(48px,6vw,80px);padding:0}
.hb li{padding:clamp(28px,3.4vw,44px) 0;border-top:1px solid var(--rule)}.hb li:first-child{border-top:2px solid var(--ink)}
.hb a{position:relative;display:flex;flex-direction:column;min-height:240px;padding-left:284px;color:var(--ink);text-decoration:none}.hb a.sf{min-height:0;padding-left:0}
.hb img{position:absolute;left:0;top:0;width:240px;height:100%;object-fit:cover;object-position:50% 80%;border-radius:3px;background:#07090F}
.hb h2{font:400 clamp(34px,3.5vw,46px)/1.05 var(--serif);letter-spacing:-.01em;margin:-.145em 0 0;text-wrap:balance}
.hb li:first-child a{min-height:300px}.hb li:first-child h2{font-size:clamp(40px,4.6vw,60px);line-height:1.02;margin-top:-.13em}
.hb p{margin:16px 0 0;font-size:18px;line-height:1.5;color:#3B4056;max-width:55ch}.hb li:first-child p{font-size:20px;margin-top:20px}
.hb .pe{margin:auto 0 -.34em;padding-top:24px;font-size:16px;line-height:1.4;display:flex;flex-wrap:wrap;gap:4px 24px;align-items:baseline}
.hb .pe b{font-weight:600;color:var(--co);text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:5px}.hb .pe small{font-size:15px;color:var(--mute)}
.hb a:hover h2{color:var(--co)}.hb a:hover .pe b{text-decoration-thickness:2px}
@media(max-width:900px){.hb a,.hb li:first-child a{padding-left:196px;min-height:200px}.hb img{width:160px}}
@media(max-width:620px){.hb a,.hb li:first-child a{display:grid;grid-template-columns:104px minmax(0,1fr);column-gap:18px;align-items:start;padding-left:0;min-height:0}
.hb img{position:static;width:104px;height:124px}.hb h2{font-size:29px;line-height:1.06}.hb p,.hb .pe{grid-column:1/-1}.hb p,.hb li:first-child p{font-size:17px;margin-top:16px}.hb .pe{padding-top:14px;margin-bottom:0}
.hb li:first-child a{display:flex}.hb li:first-child img{width:200px;height:250px;margin-bottom:26px}.hb li:first-child h2{font-size:40px}}
"""


def build_hub(out_dir, icon_tag):
    url = SITE + 'artigos/'
    title = 'Artigos do NowHawk: análises para quem decide | NowHawk'
    desc = 'Textos do NowHawk sobre decisão, informação e economia, com a fonte de cada número.'
    trail = [('Início', SITE), ('Artigos', url)]
    items = sorted(ARTIGOS, key=lambda a: a['published'], reverse=True)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'pt-BR',
         'isPartOf': {'@id': SITE + '#website'}, 'publisher': pecas.ORG, 'breadcrumb': {'@id': url + '#crumbs'},
         'mainEntity': {'@type': 'ItemList', 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}artigos/{a["slug"]}/', 'name': a['title']}
             for i, a in enumerate(items)]}},
        pecas.crumbs_ld(url, trail)]}
    lis = ''
    for a in items:
        foto = f'<img src="/assets/{a["capa"]}" width="480" height="600" alt="">' if a.get('capa') else ''
        quem = 'Tenório Rocha, ' if a.get('assinado') else ''
        lis += (f'<li><a{"" if foto else " class=sf"} href="/artigos/{a["slug"]}/">{foto}<h2>{esc(a["title"])}</h2><p>{esc(a["desc"])}</p>'
                f'<span class="pe"><b>Ler o artigo</b><small>{quem}{data_longa(a["published"])}</small></span></a></li>')
    body = f'{crumbs(trail)}\n<h1>Artigos.</h1>\n<p class="lead">{esc(desc)}</p>\n<ul class="hb">{lis}</ul>\n'
    h = page(title, desc, url, ld, icon_tag, body).replace('<main class="w">', '<main class="w hub">', 1)
    h = h.replace('</style>', CSS_HUB + '</style>', 1)
    pecas.write(out_dir, 'artigos', h)
    return url


def build_all(out_dir, home_html):
    icon_tag, mark = pecas.brand(home_html)
    pecas.brand_mark[0] = mark
    rows, fresh = [], []
    today = datetime.now(pecas.BRT).date()
    last = max(a['modified'] for a in ARTIGOS)
    rows.append((build_hub(out_dir, icon_tag), 'weekly', '0.7', last, None))
    for a in ARTIGOS:
        u = (build_assinado if a.get('assinado') else build_artigo)(a, out_dir, icon_tag)
        rows.append((u, 'monthly', '0.8', a['modified'], None))
        if (today - date.fromisoformat(a['modified'])).days <= 2:
            fresh += [u, SITE + 'artigos/']
    return rows, fresh
