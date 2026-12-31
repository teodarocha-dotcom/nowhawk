"""Articles: long texts published first on nowhawk.com, with the LinkedIn and YouTube versions linked back.

Each article is a dict in ARTIGOS; the text is the approved one, word for word. build_all() writes /artigos/ and one
page per article, and returns sitemap rows plus the urls that are new today (for IndexNow)."""
from datetime import date, datetime
from urllib.parse import quote

import capa
import pecas
from divulgacoes import page, crumbs, esc, SITE

DOC = {'url': 'https://youtu.be/LjzhA3D0P4c', 'id': 'LjzhA3D0P4c', 'thumb': SITE + 'assets/documentario-2026.jpg', 'img': 'documentario-2026.jpg',
       'name': 'Guerras, IA e terras raras: o que 2026 deixa para os negócios em 2027', 'duration': '8:18',
       'alt': '3 objetos explicam 2026. Documentário do NowHawk no YouTube', 'legenda': 'Assista ao documentário no YouTube'}

INTELIGENCIA = {
    'slug': 'o-alerta-e-a-decisao-inteligencia-de-estado',
    'title': 'O alerta e a decisão: o que as empresas podem aprender com a inteligência de Estado',
    'h1': ('<span>O alerta e a decisão:</span> <span>o que as empresas podem&nbsp;aprender <br class="d">com a inteligência de&nbsp;Estado</span>'),  # line breaks
    'aba': 'O alerta e a decisão: empresas e inteligência de Estado',  # shorter, for the browser tab and Google
    'desc': ('Inteligência e contrainteligência são funções de Estado com efeito direto nas empresas. O que o relatório da Abin '
             'para 2027 e 2028 indica a quem decide.'),
    'lead': 'O relatório da Abin para 2027 e 2028 trata de crime organizado, tarifas, minerais e clima. São assuntos de Estado com efeito direto nas empresas.',
    'published': '2026-12-28', 'modified': '2026-12-28', 'assinado': True, 'leitura': 5, 'capa': 'artigo-alerta.svg',
    'og': 'artigo-o-alerta-e-a-decisao.jpg',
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

SEGURANCA = {
    'slug': 'seguranca-publica-e-economia',
    'title': 'Segurança pública e economia: o brasileiro paga duas vezes',
    'h1': '<span>Segurança pública e&nbsp;economia:</span> <span>o&nbsp;brasileiro paga duas&nbsp;vezes</span>',
    'aba': 'Segurança pública e economia: a conta paga duas vezes',
    'desc': 'O crime encarece o frete, o seguro e a energia. Quem absorve esse custo, de quem é a responsabilidade e o que já funcionou no Brasil.',
    'lead': 'O crime encarece o frete, o seguro, a energia e o produto na loja. Parte dessa despesa chega a quem já mudou a rotina por medo.',
    'published': '2026-12-30',
    'modified': '2026-12-30',
    'assinado': True,
    'leitura': 6,
    'capa': 'artigo-grade.svg',
    'og': 'artigo-seguranca-publica-e-economia.jpg',
    'about': ['segurança pública', 'custo da criminalidade', 'Custo Brasil', 'roubo de carga', 'furto de energia', 'receptação'],
    'cites': [('Custos Econômicos da Criminalidade no Brasil, Presidência da República, 2018', 'https://www.gov.br/secretariageral/pt-br/noticias/2018/junho/governo-federal-apresenta-os-custos-economicos-da-criminalidade-no-brasil'), ('Emenda Constitucional nº 142, de 2026', 'https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc142.htm'), ('Dismantling a market for stolen goods, Journal of Development Economics', 'https://doi.org/10.1016/j.jdeveco.2025.103497')],
    'body': """%ASSINATURA%
<p>Entre os brasileiros com 16 anos ou mais, 57% mudaram algum hábito por medo do crime nos 12 meses anteriores a março de 2026, segundo <a href="https://forumseguranca.org.br/wp-content/uploads/2026/05/os-gatilhos-da-inseguranca-relatorio-completo-2026.pdf" rel="noopener">pesquisa do Fórum Brasileiro de Segurança Pública com o Datafolha</a>. As mudanças mais citadas foram trocar de trajeto e deixar de sair à noite. O medo atinge também o consumo: 22,5% desistiram de comprar algum bem por receio de que fosse roubado.</p>
<p>A insegurança costuma ser tratada como assunto de polícia, mas pesa no caixa de quem produz e, quando o mercado permite o repasse, no bolso de quem compra. Em <a href="https://www2.fiern.org.br/mercado-ilicito-custa-mais-de-r-107-bilhoes-por-ano-para-a-industria/" rel="noopener">sondagem da CNI</a> com 1.398 empresas, a indústria estimou perder cerca de R$ 39 bilhões por ano com roubo, fraude, contrabando e pirataria. Para se proteger, gasta mais de R$ 68 bilhões, incluída a segurança digital. A proteção custa mais que o prejuízo.</p>
<h2>Do caminhão à conta de luz</h2>
<p>Em <a href="https://noticias.portaldaindustria.com.br/noticias/infraestrutura/cni-62-das-industrias-tem-aumento-dos-custos-por-gastos-com-seguranca-no-transporte/" rel="noopener">outra pesquisa da entidade</a>, 62% dos 1.003 executivos ouvidos disseram que a segurança no transporte elevou o custo final. Escolta, rastreamento e seguro de carga entram na planilha do frete, e o frete compõe o preço de quase tudo o que se vende no país.</p>
<p>Na energia, o repasse segue regra e pode ser medido. A Aneel informou à <a href="https://www.camara.leg.br/noticias/1283415-setor-eletrico-admite-que-consumidores-arcam-com-mais-de-r-7-bilhoes-por-furtos-e-fraudes-de-energia/" rel="noopener">Câmara dos Deputados</a>, em junho, que ligações clandestinas e fraudes em medidores custaram R$ 10,3 bilhões em 2024. Desse valor, R$ 7,1 bilhões foram cobrados na tarifa dos consumidores, inclusive dos que nunca atrasaram uma fatura.</p>
<p>Há ainda o imposto. União, estados e municípios gastaram <a href="https://fontesegura.forumseguranca.org.br/o-desafio-de-financiar-uma-seguranca-publica-nacional/" rel="noopener">R$ 163,1 bilhões</a> com segurança pública em 2025, o maior valor da série iniciada em 2016. O contribuinte financia a polícia e, como consumidor, ajuda a pagar a vigilância privada embutida no que leva para casa.</p>
<h2>Quem absorve o custo</h2>
<p>O repasse ao preço não é automático. Uma empresa com pouca concorrência consegue fazê-lo. A que disputa cada cliente reduz a margem, adia um investimento ou deixa de contratar. As pequenas saem em desvantagem, porque têm menos capacidade de diluir custos fixos, como observa a CNI. Todas enfrentam, além disso, um concorrente que não recolhe imposto nem paga fornecedor, porque vende mercadoria roubada ou contrabandeada. O avanço do crime sobre mercados legais consta do relatório da Abin que o NowHawk analisou <a href="/artigos/o-alerta-e-a-decisao-inteligencia-de-estado/">em outro artigo</a>.</p>
<p>Entre os consumidores, a diferença é de renda. Alguns centavos a mais no quilo de um alimento passam despercebidos em um orçamento folgado e fazem falta em um apertado.</p>
<h2>Um custo sem medida atualizada</h2>
<p>O número mais citado sobre o custo da criminalidade no Brasil, de 4,38% do PIB, foi publicado em 2018 pela <a href="https://www.gov.br/secretariageral/pt-br/noticias/2018/junho/governo-federal-apresenta-os-custos-economicos-da-criminalidade-no-brasil" rel="noopener">Presidência da República</a> com dados de 2015. Naquele ano, a soma chegou a R$ 285 bilhões, e cerca de metade saiu do setor privado. Esta apuração não encontrou cálculo oficial mais recente. O <a href="https://www.iadb.org/pt-br/noticias/altos-custos-do-crime-pesam-sobre-america-latina-e-o-caribe" rel="noopener">BID</a> estimou em 3,44% do PIB o custo direto do crime na América Latina e no Caribe em 2022, por outro método.</p>
<p>Sem uma medida atualizada, o debate se concentra na verba da polícia e na estatística de homicídios. O efeito sobre preços, investimento e emprego, que interessa a qualquer empresa, fica de fora.</p>
<h2>A parte do Estado</h2>
<p>A responsabilidade maior é do Estado, e a experiência recomenda cautela com a ideia de que basta gastar mais. Entre 1996 e 2015, segundo o estudo da Presidência, a despesa pública com segurança cresceu cerca de 170% acima da inflação, enquanto os homicídios passaram de 35 mil para 54 mil por ano. Desde 2018 a trajetória é de queda, com <a href="https://www.ipea.gov.br/portal/categorias/45-todas-as-noticias/noticias/16394-atlas-da-violencia-brasil-registrou-42-590-homicidios-em-2024-menor-resultado-da-serie-historica-mas-subnotificacao-preocupa" rel="noopener">42.590 registros em 2024</a>. O próprio Ipea, porém, pede cuidado com a queda: estima que outros 7.083 homicídios ficaram ocultos naquele ano em mortes sem causa definida, quase o dobro de 2023.</p>
<p>A investigação também deixa a desejar. Dos homicídios dolosos cometidos em 2024 em 19 estados, <a href="https://soudapaz.org/brasil-alcanca-maior-taxa-de-esclarecimento-de-homicidios-da-serie-historica-revela-pesquisa-do-instituto-sou-da-paz/" rel="noopener">47% haviam resultado em denúncia</a> até o fim de 2025, e esse é o melhor índice da série do Instituto Sou da Paz. Em dezembro, a <a href="https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc142.htm" rel="noopener">Emenda Constitucional 142</a> levou o Sistema Único de Segurança Pública para a Constituição, com previsão de sistemas integrados e troca de informações entre União, estados e municípios. A organização desse sistema ainda depende de lei federal.</p>
<h2>A parte de quem compra</h2>
<p>Carga roubada só dá lucro quando alguém compra. Em <a href="https://exame.com/bussola/7-em-cada-10-brasileiros-apontam-impostos-altos-como-raiz-da-pirataria/" rel="noopener">pesquisa da Nexus</a> para o Fórum Nacional Contra a Pirataria e a Ilegalidade, entidade ligada à indústria, metade dos entrevistados disse ter comprado, em 12 meses, ao menos um produto ilegal ou sem origem identificada. Para 53%, a falta de dinheiro é um argumento plausível para isso, e 73% atribuem parte do problema aos impostos altos.</p>
<p>O orçamento apertado explica muita coisa, mas não elimina a consequência. Quem compra a peça de um desmanche irregular ajuda a sustentar o furto de carros que encarece o seguro, inclusive o seu. O <a href="https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm" rel="noopener">Código Penal</a> alcança até quem adquire um bem por preço tão baixo que deveria desconfiar da origem, e a pena é bem maior quando a compra ocorre em atividade comercial.</p>
<p>Há um hábito mais difícil de mudar. O brasileiro se acostumou a tratar grade e rastreador como despesa normal de quem tem casa, carro ou loja. Ela pode ser inevitável hoje, mas aceitá-la como natural alivia a cobrança sobre quem deveria torná-la dispensável para todos.</p>
<h2>O que já funcionou</h2>
<p>Em 2014, São Paulo obrigou os desmanches a se registrar e a identificar a origem das peças. <a href="https://doi.org/10.1016/j.jdeveco.2025.103497" rel="noopener">Um estudo</a> publicado em 2025 no Journal of Development Economics estima queda de cerca de 8% no roubo e no furto de veículos nos municípios que tinham esse comércio, acompanhada de redução no preço do seguro. A lei mirou a venda das peças, e o efeito chegou ao bolso do motorista.</p>
<p>No Espírito Santo, a reorganização do sistema prisional e um programa concentrado na redução de homicídios foram avaliados na <a href="https://ideas.repec.org/a/fgv/epgrbe/v76y2023i4a83197.html" rel="noopener">Revista Brasileira de Economia</a>. Os autores calcularam R$ 2,36 em bem-estar para cada R$ 1 aplicado entre 2010 e 2014. Os dois casos têm em comum um alvo definido e resultados examinados por pesquisadores, um bom critério para julgar promessas na área, venham de que governo vierem.</p>
<p class="tese"><span>Onde o crime recua,</span> <span>viver custa menos.</span></p>
<h2>O que a empresa pode decidir</h2>
<p>Dentro da empresa, convém começar pela contabilidade. Segurança, seguro e perda costumam ficar espalhados em contas diferentes, e somá-los mostra quanto da margem vai para esse fim. Nas compras, a proteção é exigir nota e origem, e recusar o fornecedor que oferece um preço sem explicação. Registrar todas as ocorrências também ajuda, porque é com esses dados que a polícia decide onde atuar.</p>
<p>A segurança pública deveria ser discutida na mesma mesa em que se discutem juros e impostos. Para quem produz e para quem compra, a insegurança já está na conta.</p>
<p class="fts"><b>Fontes:</b> <a href="https://forumseguranca.org.br/wp-content/uploads/2026/05/os-gatilhos-da-inseguranca-relatorio-completo-2026.pdf" rel="noopener">Fórum Brasileiro de Segurança Pública e Datafolha, 2026</a>; <a href="https://www2.fiern.org.br/mercado-ilicito-custa-mais-de-r-107-bilhoes-por-ano-para-a-industria/" rel="noopener">CNI, Sondagem Especial Brasil Legal, 2026</a>; <a href="https://noticias.portaldaindustria.com.br/noticias/infraestrutura/cni-62-das-industrias-tem-aumento-dos-custos-por-gastos-com-seguranca-no-transporte/" rel="noopener">CNI e Nexus, 2026</a>; <a href="https://www.camara.leg.br/noticias/1283415-setor-eletrico-admite-que-consumidores-arcam-com-mais-de-r-7-bilhoes-por-furtos-e-fraudes-de-energia/" rel="noopener">Aneel, na Agência Câmara de Notícias, 2026</a>; <a href="https://fontesegura.forumseguranca.org.br/o-desafio-de-financiar-uma-seguranca-publica-nacional/" rel="noopener">Anuário Brasileiro de Segurança Pública, 2026</a>; <a href="https://www.gov.br/secretariageral/pt-br/noticias/2018/junho/governo-federal-apresenta-os-custos-economicos-da-criminalidade-no-brasil" rel="noopener">Presidência da República, Custos Econômicos da Criminalidade no Brasil, 2018</a> (<a href="https://www.gnsc.adv.br/wp-content/uploads/2021/10/Custos-Economicos-Criminalidade-Brasil.pdf" rel="noopener">relatório completo</a>); <a href="https://www.iadb.org/pt-br/noticias/altos-custos-do-crime-pesam-sobre-america-latina-e-o-caribe" rel="noopener">BID, 2024</a>; <a href="https://www.ipea.gov.br/portal/categorias/45-todas-as-noticias/noticias/16394-atlas-da-violencia-brasil-registrou-42-590-homicidios-em-2024-menor-resultado-da-serie-historica-mas-subnotificacao-preocupa" rel="noopener">Ipea, Atlas da Violência, 2026</a>; <a href="https://soudapaz.org/brasil-alcanca-maior-taxa-de-esclarecimento-de-homicidios-da-serie-historica-revela-pesquisa-do-instituto-sou-da-paz/" rel="noopener">Instituto Sou da Paz, 2026</a>; <a href="https://www.planalto.gov.br/ccivil_03/constituicao/emendas/emc/emc142.htm" rel="noopener">Emenda Constitucional nº 142, de 2026</a>; <a href="https://exame.com/bussola/7-em-cada-10-brasileiros-apontam-impostos-altos-como-raiz-da-pirataria/" rel="noopener">Nexus e FNCP, 2026</a>; <a href="https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm" rel="noopener">Código Penal, art. 180</a>; <a href="https://doi.org/10.1016/j.jdeveco.2025.103497" rel="noopener">Mancha, Journal of Development Economics, 2025</a>; <a href="https://ideas.repec.org/a/fgv/epgrbe/v76y2023i4a83197.html" rel="noopener">Lins, Cerqueira, Coelho e Neto, Revista Brasileira de Economia, 2023</a>.</p>
<p class="src2">Informação e análise, não recomendação de investimento.</p>""",
}

GUERRAS = {
    'slug': 'guerras-ia-e-terras-raras-2026',
    'title': 'Guerras, IA e terras raras: o que 2026 deixa para os negócios em 2027',
    'aba': 'Guerras, IA e terras raras: o que fica para 2027',  # shorter, for the browser tab and Google
    'desc': ('Três objetos explicam 2026: um navio, um chip e um ímã. O que cada gargalo muda em 6 setores e as datas de 2027 '
             'para pôr na agenda, com a fonte oficial em cada número.'),
    'busca': 'Um navio, um chip e um ímã explicam 2026. O que cada gargalo muda em 6 setores e as datas de 2027, com fonte oficial em cada número.',
    'published': '2026-12-22', 'modified': '2026-12-31', 'atualizado': True, 'filme': DOC, 'capa': 'artigo-gargalo.svg', 'og': 'artigo-guerras-ia-e-terras-raras.jpg',
    'about': ['Estreito de Ormuz', 'terras raras', 'inteligência artificial', 'chips', 'economia brasileira em 2027'],
    'cites': [('Agência Internacional de Energia, Strait of Hormuz', 'https://www.iea.org/about/oil-security-and-emergency-response/strait-of-hormuz'),
              ('Agência Internacional de Energia, Key Questions on Energy and AI', 'https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary'),
              ('Agência Internacional de Energia, Rare Earth Elements', 'https://www.iea.org/reports/rare-earth-elements/executive-summary'),
              ('ANP, Síntese mensal de comercialização de combustíveis, março de 2026', 'https://www.gov.br/anp/pt-br/centrais-de-conteudo/publicacoes/sinteses/scc/2026/sintese-voumes-marco-2026.pdf'),
              ('Ministério do Comércio da China, 24 de dezembro de 2026', 'https://english.mofcom.gov.cn/News/SpokesmansRemarks/art/2026/art_1e6a187d0c0648168872cdf251dfbfa8.html'),
              ('USGS, Mineral Commodity Summaries 2026', 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths_ver.1.2.pdf'),
              ('Lei nº 15.504, de 2026', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15504.htm'), ('Lei nº 15.506, de 2026', 'https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15506.htm'),
              ('Banco Central, Boletim Focus', 'https://www.bcb.gov.br/publicacoes/focus'),
              ('Comex Stat, MDIC', 'https://comexstat.mdic.gov.br/pt/geral'),
              ('Documentário no YouTube', 'https://youtu.be/LjzhA3D0P4c')],
    'body': """%FILME%
<p class="src2">O documentário foi gravado em 21 de dezembro de 2026. Depois disso, o Congresso americano aprovou a lei dos chips e a trégua entre China e Estados Unidos foi estendida até 10 de julho. Os trechos do vídeo que ficaram desatualizados foram retirados, e o texto abaixo já traz as duas mudanças.</p>
<p>Três objetos explicam 2026 e ajudam a ler 2027: um navio na entrada de um estreito, um chip menor que uma unha e um ímã de terras raras. Cada um é um gargalo, e quem controla um gargalo define preço, prazo e regra para os demais.</p>
<section class="sec" aria-labelledby="d1"><h2 id="d1">O estreito</h2>
<p>Pelo Estreito de Ormuz passaram, em 2025, <a href="https://www.iea.org/about/oil-security-and-emergency-response/strait-of-hormuz" rel="noopener">20 milhões de barris de petróleo e derivados por dia</a>, cerca de 25% do que o mundo transporta por mar.</p>
<p>Em 28 de fevereiro de 2026, a guerra entre Estados Unidos, Israel e Irã transformou a passagem em corredor de risco. A Agência Internacional de Energia classificou o choque como a <a href="https://www.iea.org/files/a25ddf53-cd6c-4910-ac90-16bfd28399e7/-12MAR2026_OilMarketReport.pdf" rel="noopener">maior interrupção de oferta da história</a> do mercado de petróleo.</p>
<p>No fim de abril, o barril chegou a custar <a href="https://www.iea.org/topics/the-middle-east-and-global-energy-markets" rel="noopener">mais de 60% acima</a> do nível anterior ao conflito. O risco continua: de 1º a 24 de dezembro, <a href="https://www.ukmto.org/-/media/ukmto/products/jmic_advisory_update_125_24-dec.pdf" rel="noopener">14 embarcações foram atingidas</a> no estreito, segundo o boletim divulgado pela UKMTO, da Marinha britânica.</p>
<p>O seguro acompanhou. Em março, a cobertura de guerra no Golfo chegou a cerca de <a href="https://www.spglobal.com/commodity-insights/en/news-research/latest-news/shipping/033026-war-risk-insurance-cost-off-highs-but-still-elevated-in-persian-gulf" rel="noopener">2,5% do valor do navio</a> a cada 7 dias e recuou para perto de 1% no fim do mês, segundo a S&amp;P Global.</p>
<p>O Brasil produz petróleo, mas compra diesel. O importado respondeu por <a href="https://www.gov.br/anp/pt-br/centrais-de-conteudo/publicacoes/sinteses/scc/2026/sintese-voumes-marco-2026.pdf" rel="noopener">30% do mercado em janeiro e 31% em fevereiro</a> de 2026. Em março, primeiro mês inteiro de guerra, a fatia caiu para 19%.</p></section>
<section class="sec" aria-labelledby="d2"><h2 id="d2">O chip</h2>
<p>A inteligência artificial virou uma das maiores obras de infraestrutura do mundo. Quatro empresas indicam investir, juntas, de US$ 720 bilhões a US$ 740 bilhões em 2026, cerca de 75% a mais que em 2025. A soma usa o que cada uma projetou em outubro: <a href="https://www.aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report" rel="noopener">Amazon</a>, cerca de 220 bilhões; <a href="https://abc.xyz/investor/events/event-details/2026/2026-Q3-Earnings-Call-2026-Ujou16CTw9/default.aspx" rel="noopener">Alphabet</a>, de 195 a 205; <a href="https://www.microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1" rel="noopener">Microsoft</a>, cerca de 170; <a href="https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx" rel="noopener">Meta</a>, de 135 a 145.</p>
<p>A conta de energia cresce junto. A Agência Internacional de Energia projeta que o consumo dos data centers passe de <a href="https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary" rel="noopener">485 terawatts-hora em 2025 para 950 em 2030</a>, mais do que <a href="https://www.iea.org/reports/energy-and-ai/executive-summary" rel="noopener">o Japão consome hoje</a>.</p>
<p>O chip avançado também virou assunto de Estado. Em 21 de dezembro, o Congresso dos Estados Unidos aprovou uma lei que <a href="https://www.troutman.com/insights/the-export-controls-modernization-act-is-not-just-a-chip-law-quadrupled-penalties-a-10-year-look-back-and-new-remote-access-authority/" rel="noopener">aperta a venda de chips e de máquinas de fabricação à China</a>. Sem veto, ela passa a valer por volta de 1º de janeiro de 2027. Pequim <a href="https://english.mofcom.gov.cn/News/SpokesmansRemarks/art/2026/art_4911043276b6437b875d6237d666bc1a.html" rel="noopener">protestou</a> e afirmou que a lei eleva custos e interrompe a cooperação em pesquisa.</p>
<p>No Brasil, a disputa passa pela regra. A <a href="https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15504.htm" rel="noopener">Lei nº 15.504</a>, de setembro, criou o Redata, que suspende tributos federais na compra de equipamentos para data centers. O regime ainda <a href="https://www.datacenterdynamics.com/br/not%C3%ADcias/retrospectiva-2026-brasil-sanciona-o-redata-soma-660-mw-em-data-centers-em-constru%C3%A7%C3%A3o-e-entra-em-2027-%C3%A0-espera-do-decreto/" rel="noopener">depende de um decreto</a> para funcionar.</p></section>
<section class="sec" aria-labelledby="d3"><h2 id="d3">O ímã</h2>
<p>Terras raras são <a href="https://www.iea.org/news/new-projects-partnerships-and-policies-are-needed-to-address-supply-chain-risks-for-rare-earth-elements" rel="noopener">17 elementos químicos</a>. Alguns formam ímãs potentes, usados em carros elétricos, data centers, robôs e sistemas de defesa.</p>
<p>A dificuldade está em refinar, mais do que em achar a rocha. Em 2024, a China respondeu por <a href="https://www.iea.org/reports/rare-earth-elements/executive-summary" rel="noopener">60% da mineração, 91% do refino e 94% da produção</a> desses ímãs. Em 2025, a fatia do refino recuou para <a href="https://www.iea.org/files/19c60aa0-ee07-4a20-a138-33c967ac5008/GlobalCriticalMineralsOutlook2026.pdf" rel="noopener">85%</a>.</p>
<p>Desde <a href="https://english.mofcom.gov.cn/Policies/AnnouncementsOrders/art/2025/art_0dd87cbee7b045bf93fabe6ab2faceee.html" rel="noopener">abril de 2025</a>, sete desses elementos só saem da China com licença. Regras mais amplas, anunciadas em outubro de 2025, seguem suspensas pela trégua comercial com os Estados Unidos. A trégua venceria em 10 de janeiro e foi estendida <a href="https://english.mofcom.gov.cn/News/SpokesmansRemarks/art/2026/art_1e6a187d0c0648168872cdf251dfbfa8.html" rel="noopener">até 10 de julho de 2027</a>.</p>
<p>O Brasil tem a segunda maior reserva do mundo, <a href="https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-rare-earths_ver.1.2.pdf" rel="noopener">cerca de 21 milhões de toneladas</a>, atrás da China, com 44 milhões. Em 2025, porém, produziu 2 mil toneladas, perto de 0,5% do total mundial. A mina Serra Verde, em Goiás, foi comprada em setembro pela americana <a href="https://www.sec.gov/Archives/edgar/data/0001970622/000121390026045339/ea028691001ex99-1.htm" rel="noopener">USA Rare Earth</a>, em negócio anunciado por cerca de US$ 2,8 bilhões.</p>
<p>No mesmo mês, a <a href="https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15506.htm" rel="noopener">Lei nº 15.506</a> criou a política nacional de minerais críticos, com um fundo garantidor de até R$ 2 bilhões e até R$ 5 bilhões em créditos fiscais de 2030 a 2034 para o beneficiamento feito no país.</p></section>
<section class="sec" aria-labelledby="d4"><h2 id="d4">O que muda em 6 setores</h2>
<ul class="chg">
<li><b>Agronegócio:</b> o Brasil importa <a href="https://www.gov.br/agricultura/pt-br/assuntos/insumos-agropecuarios/insumos-agricolas/fertilizantes/plano-nacional-de-fertilizantes/o-plano-nacional-de-fertilizantes" rel="noopener">mais de 80%</a> dos fertilizantes que usa. O preço médio da ureia importada subiu de US$ 407 por tonelada em fevereiro para US$ 586 em junho e voltou a US$ 428 em novembro, segundo o <a href="https://comexstat.mdic.gov.br/pt/geral" rel="noopener">Comex Stat</a>. Se Ormuz fechar de novo, o efeito aparece nessa conta.</li>
<li><b>Energia e clima:</b> o governo paga <a href="https://www.in.gov.br/web/dou/-/portaria-mf-n-2.946-de-25-de-setembro-de-2026-734809664" rel="noopener">R$ 2,12 por litro</a> a produtores e importadores para conter o preço do diesel. A última prorrogação, <a href="https://www.in.gov.br/web/dou/-/portaria-mf-n-3.832-de-24-de-dezembro-de-2026-752659022" rel="noopener">por 30 dias</a>, começou em 27 de dezembro. O prazo termina em 25 de janeiro.</li>
<li><b>Serviços financeiros:</b> a Selic está em 13,75%, e o <a href="https://www.bcb.gov.br/publicacoes/focus" rel="noopener">Focus de 28 de dezembro</a> projeta 12,75% no fim de 2027. Os bancos previram <a href="https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Pesquisa%20de%20Tecnologia%20Banc%C3%A1ria%202026%20-%20Vol_%202%20Vers%C3%A3o%20Completa.pdf" rel="noopener">R$ 50,4 bilhões em tecnologia</a> em 2026, cerca de R$ 3 bilhões em inteligência artificial e dados.</li>
<li><b>Indústria e logística:</b> motores e equipamentos dependem de ímãs feitos na China. Nos remédios, a dependência é parecida: a produção nacional de princípios ativos atende <a href="https://visaemdebate.incqs.fiocruz.br/index.php/visaemdebate/article/view/2590" rel="noopener">cerca de 6% da demanda</a>. A trégua dá 6 meses para rever estoques e fornecedores.</li>
<li><b>Setor público:</b> 2026 escreveu as leis, e 2027 cobra a execução. Faltam o decreto do Redata e a votação da Lei Geral da Inteligência Artificial, que a Câmara deixou para <a href="https://www.camara.leg.br/noticias/1331837-votacao-do-projeto-da-lei-geral-de-inteligencia-artificial-fica-para-fevereiro" rel="noopener">o início de fevereiro</a>. O texto do Senado <a href="https://www12.senado.leg.br/noticias/materias/2024/12/10/senado-aprova-regulamentacao-da-inteligencia-artificial-texto-vai-a-camara" rel="noopener">prevê pagamento a autores</a> cujas obras treinem sistemas comerciais.</li>
<li><b>Varejo e consumo:</b> eletrônicos e eletrodomésticos levam chips e ímãs, e o câmbio define parte do preço. O Focus projeta dólar a R$ 5,55 e inflação de 5,38% em 2027, acima do teto da meta, de 4,5%.</li>
</ul></section>
<section class="sec" aria-labelledby="d5"><h2 id="d5">As datas de 2027</h2>
<ul class="chg">
<li><b>1º de janeiro:</b> data prevista para a lei americana dos chips começar a valer.</li>
<li><b>25 de janeiro:</b> fim do prazo atual da subvenção ao diesel.</li>
<li><b>Início de fevereiro:</b> votação da Lei Geral da Inteligência Artificial na Câmara.</li>
<li><b>10 de julho:</b> fim da trégua comercial entre China e Estados Unidos.</li>
</ul></section>
<p class="src2">Cada número traz o link da fonte. Conferido em 31 de dezembro de 2026.</p>
<p class="note">Veja também o <a href="/calendario-economico/">calendário econômico de 2027</a>.</p>
<p class="src2"><i>Informação e análise, não recomendação de investimento.</i></p>""",
}

ARTIGOS = [SEGURANCA, INTELIGENCIA, GUERRAS, {
    'slug': 'tomada-de-decisao-na-era-do-excesso-de-informacao',
    'title': 'Tomada de decisão na era do excesso de informação',
    'desc': ('Em 1971, Herbert Simon escreveu que a riqueza de informação cria uma pobreza de atenção. '
             'Os números de Gloria Mark, Microsoft e McKinsey sobre quem decide com pouca atenção sobrando.'),
    'busca': 'Muita informação cria pobreza de atenção, escreveu Herbert Simon em 1971. Os números sobre quem decide com pouca atenção sobrando.',
    'published': '2026-12-21', 'modified': '2026-12-28', 'capa': 'artigo-excesso.svg', 'og': 'artigo-tomada-de-decisao.jpg',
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
<section class="sec" aria-labelledby="a4"><h2 id="a4">Poucos números, com a fonte</h2>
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
    img = f'{SITE}assets/{a["og"]}'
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
            + (f' · atualizado em {data_longa(a["modified"])}' if a.get('atualizado') else '')
            + (f' · também no <a href="{a["linkedin"]}" rel="noopener">LinkedIn</a>' if a.get('linkedin') else '') + '</p>\n'
            + (a['body'].replace('%FILME%', filme_html(filme)) if filme else a['body']) + contraditorio(a))
    h = page(title, a.get('busca', a['desc']), url, ld, icon_tag, body, kind='article')
    h = h.replace('<style>', '<style>' + CSS + CSS_CTD, 1)
    h = h.replace(f'{SITE}assets/og-pt-6.png', img).replace('og:image:width" content="1200"', 'og:image:width" content="1280"').replace('og:image:height" content="630"', 'og:image:height" content="720"')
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
    h = h.replace(f'{SITE}assets/og-pt-6.png', og).replace('og:image:width" content="1200"', 'og:image:width" content="1280"').replace('og:image:height" content="630"', 'og:image:height" content="720"')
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
        foto = f'<img src="/assets/{a["capa"]}" width="480" height="600" loading="lazy" alt="">' if a.get('capa') else ''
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
