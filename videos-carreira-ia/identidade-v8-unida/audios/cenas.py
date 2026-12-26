# Série "Profissões da IA" (23/12/2026). Fontes: LinkedIn Empregos em Alta 2026 Brasil (via Forbes Brasil 08/01/2026);
# Robert Half Guia Salarial 2026 (via Canaltech 28/12/2025): Engenheiro(a) de IA p25 19,5 mil, p50 25 mil, p75 27,1 mil.
SERIE, TOTAL = "PROFISSÕES DA IA", 6
VIDEOS = {}
VIDEOS["01-engenheiro-de-ia"] = dict(titulo="Engenheiro de IA: a profissão que mais cresce no Brasil", scenes=[
 ("25 mil por mês, e 6 em cada 10 vagas são de casa. Essa é a profissão que mais cresce no Brasil.", "x", dict(at=["25", "casa.", "cresce"])),
 ("Mas não é salário de quem está começando. É o engenheiro de IA. E não, ele não cria o ChatGPT.", "x", dict(at=["começando.", "engenheiro", "ChatGPT."])),
 ("Ele pega uma IA que já existe e faz ela funcionar dentro da empresa. Por exemplo: um assistente que responde o cliente consultando as regras certas, sem inventar.", "x", dict(at=["existe", "empresa.", "assistente", "regras", "inventar."])),
 ("As vagas se concentram em São Paulo, Florianópolis e Recife.", "x", dict(at=["São", "Florianópolis", "Recife."])),
 ("Quem chega nesse cargo veio, em geral, de programação ou de dados, com uns três anos e meio de experiência.", "x", dict(at=["programação", "dados,", "três"])),
 ("Não programa? Esse não é o seu primeiro passo. Mas esse trabalho chega na sua área: alguém precisa explicar à IA as regras do negócio e conferir se ela acertou. Esse alguém pode ser você.", "x", dict(at=["programa?", "área:", "regras", "acertou.", "você."])),
 ("Só um cuidado: o ranking mede quanto a profissão cresceu, não quantas vagas existem.", "x", dict(at=["cresceu,", "vagas"])),
 ("No próximo: o engenheiro que trabalha dentro do cliente. Comente CARREIRA e eu te mando o mapa dessas profissões.", "x", dict(at=["próximo:", "CARREIRA", "mapa"])),
])

# Novo final do EP 01 (Jorge 23/12 14h: quebrar em 3 caminhos)
VIDEOS["01-final"] = dict(titulo="final", scenes=[
 ("E agora: você já programa, quer aprender ou não quer programar? Fiz um vídeo pra cada caminho. Comente CARREIRA e eu te mando o mapa.", "x", dict(at=["programa,", "aprender", "programar?", "CARREIRA"])),
])
VIDEOS["01a-ja-programa"] = dict(titulo="Já programa? O caminho até engenheiro de IA", scenes=[
 ("Quem vira engenheiro de IA no Brasil veio, quase sempre, de programação ou de dados. Se você já programa, o caminho começa aqui.", "x", dict(at=["engenheiro", "programação", "começa"])),
 ("A primeira virada: você não vai treinar uma IA do zero. Vai pegar um modelo pronto e fazer ele funcionar com os dados da empresa.", "x", dict(at=["treinar", "pronto", "dados"])),
 ("As vagas pedem três coisas: saber usar esses modelos, fazer a IA consultar os documentos antes de responder, e encadear etapas num fluxo.", "x", dict(at=["três", "usar", "consultar", "encadear"])),
 ("E o que mais separa uma demonstração de um produto: medir se a IA acertou. Monte um assistente sobre documentos públicos e mostre onde ele erra.", "x", dict(at=["demonstração", "medir", "Monte", "erra."])),
 ("Esse projeto mostra, na prática, o que você sabe fazer.", "x", dict(at=["projeto", "prática,"])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar em cada etapa.", "x", dict(at=["CARREIRA", "mapa"])),
])
VIDEOS["01b-quer-aprender"] = dict(titulo="Não programa e quer virar engenheiro de IA?", scenes=[
 ("Não sabe programar e quer chegar na profissão que mais cresce no Brasil? Dá. Mas quem chega lá tem, em média, três anos e meio de experiência antes.", "x", dict(at=["programar", "cresce", "Dá.", "três"])),
 ("Primeiro degrau: lógica e Python básico. Aqui a IA ajuda muito: peça pra ela explicar o erro, não pra te dar o código pronto.", "x", dict(at=["Primeiro", "Python", "explicar", "pronto."])),
 ("Segundo: dados. Sair da planilha e aprender a consultar uma base de dados.", "x", dict(at=["Segundo:", "planilha", "consultar"])),
 ("Terceiro: usar uma IA pronta dentro de um projeto seu, pequeno, que resolva um problema real.", "x", dict(at=["Terceiro:", "projeto", "real."])),
 ("Seja realista: o seu primeiro cargo provavelmente vai ser de dados ou de desenvolvimento. E tudo bem, é a mesma escada.", "x", dict(at=["realista:", "dados", "escada."])),
 ("Comente CARREIRA e eu te mando o mapa com cursos pra cada degrau.", "x", dict(at=["CARREIRA", "cursos"])),
])
VIDEOS["01c-nao-quer-programar"] = dict(titulo="Não quer programar? O que fazer na era da IA", scenes=[
 ("Não quer programar? A IA que esse engenheiro constrói não funciona sem alguém que entende do negócio. E esse alguém pode ser você.", "x", dict(at=["programar?", "engenheiro", "negócio.", "você."])),
 ("Primeiro: seja quem escreve as regras. Como a sua área decide um desconto, uma troca, uma prioridade. Sem isso, a IA inventa.", "x", dict(at=["Primeiro:", "desconto,", "troca,", "prioridade.", "inventa."])),
 ("Segundo: seja quem testa. Monte vinte perguntas reais com a resposta certa e confira se a IA acerta.", "x", dict(at=["Segundo:", "vinte", "confira"])),
 ("Terceiro: seja quem ensina o time a usar. Toda empresa que coloca IA precisa disso.", "x", dict(at=["Terceiro:", "time", "precisa"])),
 ("Só um cuidado: faça isso com as ferramentas que a sua empresa liberou.", "x", dict(at=["cuidado:", "liberou."])),
 ("Isso já é trabalho com IA, e cabe no seu cargo de hoje. Comente CARREIRA e eu te mando o mapa.", "x", dict(at=["trabalho", "hoje.", "CARREIRA"])),
])
# EP 01 v2: sem a cena "Não programa?" (virou o vídeo 01c) e com o final que chama pros 3 caminhos
VIDEOS["01-engenheiro-de-ia-v2"] = dict(titulo=VIDEOS["01-engenheiro-de-ia"]["titulo"], scenes=[VIDEOS["01-engenheiro-de-ia"]["scenes"][i] for i in (0, 1, 2, 3, 4, 6)] + VIDEOS["01-final"]["scenes"])
# EP 02 · Forward Deployed Engineer (23/12, texto v1 em roteiros.md; Jorge: "podemos ir para os outros")
VIDEOS["02-forward-deployed-engineer"] = dict(titulo="Forward Deployed Engineer: o engenheiro que vai pra dentro do cliente", scenes=[
 ("Em um ano, as vagas pra esse cargo foram de 643 pra mais de 5 mil. E quase ninguém no Brasil sabe o nome dele.", "x", dict(at=["643", "mil.", "ninguém"])),
 ("Forward Deployed Engineer. Em português: o engenheiro que vai pra dentro do cliente.", "x", dict(at=["Forward", "português:", "cliente."])),
 ("A IA que a empresa comprou não funciona sozinha. Esse profissional senta com o time, entende como o trabalho é feito de verdade e adapta a IA pra aquele caso.", "x", dict(at=["comprou", "sozinha.", "senta", "entende", "adapta"])),
 ("Por isso ele é metade engenheiro, metade consultor: programa, mas passa boa parte do tempo conversando com gente.", "x", dict(at=["engenheiro,", "consultor:", "programa,", "conversando"])),
 ("Quem chega lá costuma vir de engenharia de software, de dados ou de consultoria técnica. E já aparecem vagas remotas abertas pra quem mora no Brasil.", "x", dict(at=["software,", "dados", "consultoria", "remotas"])),
 ("Cuidado com o número: ele é de fora e partiu de uma base pequena. Mas o recado vale: saber programar e saber conversar com cliente, juntos, ficou raro.", "x", dict(at=["Cuidado", "pequena.", "programar", "conversar", "raro."])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra esse cargo.", "x", dict(at=["CARREIRA", "mapa"])),
])

VIDEOS["03-engenheiro-de-agentes"] = dict(titulo="Engenheiro de agentes de IA: quem faz a IA trabalhar sozinha", scenes=[
 ("86 mil vagas num só ano pediram a mesma habilidade nova. E não é escrever prompt.", "x", dict(at=["86", "ano", "nova.", "prompt."])),
 ("É construir agentes de IA. O cargo: engenheiro de agentes.", "x", dict(at=["construir", "cargo:", "agentes."])),
 ("A diferença: um chatbot responde. Um agente recebe uma meta, divide em etapas, usa os sistemas da empresa e entrega o resultado.", "x", dict(at=["diferença:", "chatbot", "agente", "meta,", "etapas,", "sistemas", "empresa", "entrega"])),
 ("O engenheiro decide o que o agente pode fazer sozinho, onde ele para e pede aprovação de uma pessoa, e como descobrir quando ele errou.", "x", dict(at=["engenheiro", "sozinho,", "onde", "para", "aprovação", "como", "errou."])),
 ("Quem chega lá costuma vir de engenharia de software ou de dados. E essas vagas pagam acima até da média das vagas de IA.", "x", dict(at=["Quem", "software", "ou", "dados.", "E", "pagam", "média"])),
 ("Cuidado com o número: ele é de fora. Mas no Brasil a fatia de vagas que pedem IA mais que triplicou em um ano.", "x", dict(at=["Cuidado", "fora.", "Brasil", "fatia", "pedem", "IA", "mais", "triplicou"])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra esse cargo.", "x", dict(at=["CARREIRA", "mapa"])),
])

# ---- Série Certificações da IA (roadmap, texto v2 do PC 24/12) · visual toon do EP01 (motion/toon-kit.html + motion/specs/<slug>.js)
VIDEOS["c01-certificacoes-engenheiro-de-ia"] = dict(titulo="Certificações para engenheiro de IA: o roadmap", scenes=[
 ("Nos Estados Unidos, as vagas que pedem certificação de IA cresceram 450% em seis meses. Esse é o roadmap pra engenheiro de IA.", "x", dict(at=["Unidos,", "certificação", "450%", "roadmap"])),
 ("Antes de escolher a prova, olhe as vagas que você quer: elas dizem qual nuvem pedem. As três grandes são Azure, Google Cloud e AWS.", "x", dict(at=["prova,", "vagas", "nuvem", "Azure,", "Google", "AWS."])),
 ("Degrau 1, fundamentos: a AI-901 da Microsoft ou a AI Practitioner da AWS.", "x", dict(at=["Degrau", "AI-901", "Practitioner"])),
 ("Degrau 2, quem constrói: a AI-103 da Microsoft, que substituiu a AI-102, a certificação de IA que mais cresceu em vagas. Ou a Machine Learning Engineer Associate da AWS.", "x", dict(at=["Degrau", "AI-103", "AI-102,", "cresceu", "Machine"])),
 ("Degrau 3: a Professional Machine Learning Engineer do Google, pra quem já coloca modelos em produção.", "x", dict(at=["Degrau", "Professional", "produção."])),
 ("Cuidado: a Machine Learning Specialty da AWS saiu de linha, e as vagas que pediam ela caíram 86%. Não estude pra prova que acabou.", "x", dict(at=["Cuidado:", "Specialty", "linha,", "86%.", "acabou."])),
 ("Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.", "x", dict(at=["CERTIFICAÇÃO", "roadmap"])),
])
VIDEOS["c02-certificacoes-forward-deployed"] = dict(titulo="Forward Deployed Engineer: o roadmap de certificações", scenes=[
 ("Não existe certificação de Forward Deployed Engineer. Mas existe um caminho, e ele começa pela nuvem que mais aparece nas vagas.", "x", dict(at=["Não", "Engineer.", "caminho,", "nuvem"])),
 ("Olhe as vagas que você quer e veja qual nuvem elas pedem. As três grandes são Azure, Google Cloud e AWS.", "x", dict(at=["vagas", "nuvem", "Azure,", "Google", "AWS."])),
 ("Degrau 1: uma certificação de arquitetura de nuvem, como a Solutions Architect Associate da AWS ou a equivalente da sua nuvem.", "x", dict(at=["Degrau", "arquitetura", "Solutions", "equivalente"])),
 ("Degrau 2: IA aplicada, com a AI-103 da Microsoft ou a Machine Learning Engineer Associate da AWS.", "x", dict(at=["Degrau", "aplicada,", "AI-103", "Machine"])),
 ("Degrau 3, o que nenhuma prova dá: um caso real com cliente, do problema até o resultado.", "x", dict(at=["Degrau", "nenhuma", "caso", "problema", "resultado."])),
 ("Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.", "x", dict(at=["CERTIFICAÇÃO", "roadmap"])),
])
VIDEOS["c03-certificacoes-sem-codigo"] = dict(titulo="Certificação de IA sem programar: o roadmap", scenes=[
 ("Tem certificação de IA que custa 99 dólares e não pede nenhuma linha de código. E ela é o primeiro degrau desse roadmap.", "x", dict(at=["certificação", "99", "código.", "primeiro"])),
 ("Degrau 1: a Generative AI Leader, do Google. Prova de noventa minutos, e a preparação oficial é gratuita.", "x", dict(at=["Degrau", "Generative", "noventa", "gratuita."])),
 ("Se a sua empresa usa outra nuvem, as equivalentes são a AI Practitioner da AWS e a AI-901 da Microsoft.", "x", dict(at=["outra", "Practitioner", "AI-901"])),
 ("Degrau 2: escolha a nuvem pelo mercado. Olhe as vagas da sua área e veja qual elas pedem: Azure, Google Cloud ou AWS.", "x", dict(at=["Degrau", "mercado.", "vagas", "Azure,", "AWS."])),
 ("Degrau 3: aplique num processo real da sua área e mostre o antes e o depois. Certificado sem uso vira enfeite.", "x", dict(at=["Degrau", "processo", "antes", "depois.", "enfeite."])),
 ("Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.", "x", dict(at=["CERTIFICAÇÃO", "roadmap"])),
])
VIDEOS["c04-certificacoes-governanca"] = dict(titulo="Governança de IA: a certificação que é sobre risco", scenes=[
 ("Existe uma certificação de IA que nem é sobre tecnologia: é sobre risco. E ela custa quase 800 dólares.", "x", dict(at=["certificação", "tecnologia:", "risco.", "800"])),
 ("Degrau 1: entender o básico de IA, com a Generative AI Leader do Google ou a AI Practitioner da AWS.", "x", dict(at=["Degrau", "básico", "Generative", "Practitioner"])),
 ("Degrau 2: a AIGP, da IAPP, a associação internacional de profissionais de privacidade. Ela mostra que você sabe governar o uso de IA numa empresa.", "x", dict(at=["Degrau", "AIGP,", "IAPP,", "privacidade.", "governar"])),
 ("A prova custa 649 dólares pra associado e 799 pra quem não é, e o certificado vale por dois anos.", "x", dict(at=["649", "799", "dois"])),
 ("Quem mais aproveita: jurídico, compliance, privacidade e auditoria. Se a sua área já cuida de LGPD, esse é o próximo passo natural.", "x", dict(at=["jurídico,", "compliance,", "privacidade", "auditoria.", "LGPD,", "próximo"])),
 ("Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.", "x", dict(at=["CERTIFICAÇÃO", "roadmap"])),
])

VIDEOS["04-gerente-de-produto-de-ia"] = dict(titulo="Gerente de produto de IA: a vaga de IA que não pede programação", scenes=[
 ("84% das vagas de gerente de produto de IA não citam nenhuma linguagem de programação. Mas tem uma habilidade que elas cobram.", "x", dict(at=["84%", "linguagem", "habilidade"])),
 ("O cargo é gerente de produto de IA. Ele decide o que a IA do produto deve fazer, pra quem, e quando ela está boa o suficiente pra lançar.", "x", dict(at=["gerente", "decide", "quem,", "lançar."])),
 ("Num levantamento com mais de 2 mil vagas, o que mais aparece é o básico de produto: roadmap, em 76% delas.", "x", dict(at=["levantamento", "básico", "roadmap,", "76%"])),
 ("A habilidade nova é avaliar a IA: criar testes que mostram se a resposta está certa antes de chegar no cliente. Quando a vaga separa obrigatório de desejável, isso cai no obrigatório em 66% das vezes.", "x", dict(at=["avaliar", "testes", "cliente.", "obrigatório", "66%"])),
 ("A mediana anunciada é de 193 mil dólares por ano, e as vagas pedem uns 5 anos de experiência.", "x", dict(at=["193", "5"])),
 ("Cuidado: é um levantamento independente, com vagas do mundo todo, a maioria fora do Brasil. Use como direção, não como regra.", "x", dict(at=["Cuidado:", "independente,", "Brasil.", "direção,"])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra esse cargo.", "x", dict(at=["CARREIRA", "mapa"])),
])
VIDEOS["05-vagas-da-anthropic"] = dict(titulo="Quem trabalha na empresa que faz o Claude? As vagas da Anthropic", scenes=[
 ("A empresa que faz o Claude tem 736 vagas abertas. E só 1 em cada 10 é pra pesquisar inteligência artificial.", "x", dict(at=["Claude", "736", "pesquisar"])),
 ("O resto se espalha por áreas que não são de pesquisa: IA aplicada, produto, finanças, segurança e jurídico.", "x", dict(at=["resto", "aplicada,", "produto,", "finanças,", "segurança", "jurídico."])),
 ("Um cargo que aparece muito: Applied AI Architect. É quem senta com a empresa cliente e desenha como colocar o Claude no trabalho dela.", "x", dict(at=["Applied", "senta", "desenha", "trabalho"])),
 ("Outro cuida do depois: acompanha o cliente até a IA virar uso de verdade no dia a dia.", "x", dict(at=["depois:", "acompanha", "verdade"])),
 ("E tem um time inteiro só pra segurança do uso: define o que pode, o que não pode e investiga abuso.", "x", dict(at=["segurança", "pode,", "não", "abuso."])),
 ("Hoje nenhuma dessas vagas é no Brasil. Mas o recado vale pra cá: a IA abre vaga pra quem sabe explicar, implantar e cuidar, não só pra quem programa.", "x", dict(at=["nenhuma", "Brasil.", "explicar,", "implantar", "cuidar,", "programa."])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra cada um desses caminhos.", "x", dict(at=["CARREIRA", "mapa"])),
])

# ---- Série "Mercado de IA em números" (PwC Barômetro de Empregos de IA 2026, página oficial pwc.com.br, 06/08/2026) · visual toon
VIDEOS["m01-vagas-de-ia-no-brasil"] = dict(titulo="As vagas que pedem IA quase triplicaram no Brasil", scenes=[
 ("Em 2025, o Brasil abriu menos vagas em quase tudo. Menos num tipo: as que pedem IA quase triplicaram.", "x", dict(at=["2025,", "menos", "tipo:", "triplicaram."])),
 ("Eram 1,1% dos anúncios em 2024. Em 2025, viraram 3,6%. Quase 119 mil vagas a mais em um ano.", "x", dict(at=["1,1%", "3,6%.", "119"])),
 ("E não é só vaga de programador. A PwC dividiu as profissões em quatro grupos, do mais exposto à IA ao menos exposto.", "x", dict(at=["programador.", "quatro", "mais", "menos"])),
 ("O grupo mais exposto teve 2,5 milhões de vagas em 2025. Quatro vezes mais que o grupo menos exposto.", "x", dict(at=["2,5", "Quatro"])),
 ("Cuidado: todos os grupos perderam vagas de 2024 pra 2025. Ou seja: tem menos vaga no geral, e uma fatia maior delas pede IA.", "x", dict(at=["Cuidado:", "todos", "menos", "maior"])),
 ("Comente CARREIRA e eu te mando o estudo com os números do Brasil.", "x", dict(at=["CARREIRA", "estudo"])),
])
VIDEOS["m02-habilidades-novas"] = dict(titulo="Seu cargo tem o mesmo nome, mas pede outras habilidades", scenes=[
 ("Nas profissões mais expostas à IA, cada cargo ganhou, em média, 314 habilidades novas em quatro anos.", "x", dict(at=["profissões", "314", "quatro"])),
 ("Nas menos expostas, foram 88. Ou seja: o seu cargo pode continuar com o mesmo nome, mas pedir outra coisa.", "x", dict(at=["88.", "nome,", "outra"])),
 ("No Brasil, as habilidades das profissões mais expostas mudam mais que o dobro das menos expostas.", "x", dict(at=["Brasil,", "mudam", "dobro"])),
 ("E o que entra de novo não é só técnico. No mundo, as tarefas novas dessas funções têm duas vezes e meia mais chance de depender de empatia, julgamento e criatividade.", "x", dict(at=["técnico.", "mundo,", "meia", "empatia,", "julgamento", "criatividade."])),
 ("Na prática: a IA assume parte da rotina, e cobra de você a parte que ela não faz.", "x", dict(at=["prática:", "rotina,", "não"])),
 ("Comente CARREIRA e eu te mando o estudo com os números do Brasil.", "x", dict(at=["CARREIRA", "estudo"])),
])
VIDEOS["m03-junior-pedindo-senior"] = dict(titulo="Vaga de júnior pedindo sênior não é impressão sua", scenes=[
 ("Vaga de entrada pedindo coisa de sênior não é impressão sua. Esse tipo de vaga cresceu 35% desde 2019.", "x", dict(at=["entrada", "sênior", "35%"])),
 ("Nos setores mais expostos à IA, o número total de vagas de início de carreira parou de crescer. Mas as que já pedem competência de nível sênior aumentaram.", "x", dict(at=["setores", "parou", "sênior", "aumentaram."])),
 ("A leitura do estudo: as empresas vão ter que preparar gente pra decisões mais complexas muito mais cedo.", "x", dict(at=["leitura", "preparar", "complexas", "cedo."])),
 ("E tem prêmio pra quem chega lá. Nos empregos em que a IA exige mais especialização, os salários sobem 42% a mais.", "x", dict(at=["prêmio", "especialização,", "42%"])),
 ("O que fazer: não espere a empresa te dar o primeiro projeto com IA. Leve um resolvido.", "x", dict(at=["fazer:", "espere", "resolvido."])),
 ("Comente CARREIRA e eu te mando o estudo com os números do Brasil.", "x", dict(at=["CARREIRA", "estudo"])),
])

VIDEOS["c05-certificacoes-agentes"] = dict(titulo="Certificações para agentes de IA: o roadmap", scenes=[
 ("86 mil vagas pediram agentes de IA em um ano. Esse é o roadmap de certificações pra chegar nelas.", "x", dict(at=["86", "agentes", "roadmap"])),
 ("Degrau 1, fundamentos: a AI-901 da Microsoft ou a AI Practitioner da AWS.", "x", dict(at=["Degrau", "AI-901", "Practitioner"])),
 ("Degrau 2: a AI-103 da Microsoft, que leva agentes no próprio nome: AI Apps and Agents Developer.", "x", dict(at=["Degrau", "AI-103", "nome:", "Apps"])),
 ("Ou a Generative AI Developer Professional da AWS: prova de três horas, 300 dólares, e agentes estão no conteúdo.", "x", dict(at=["Generative", "três", "300", "agentes"])),
 ("Degrau 3: a Claude Certified Architect, a primeira certificação técnica da Anthropic. Ela é pra quem constrói aplicações com o Claude, agentes e MCP.", "x", dict(at=["Degrau", "Claude", "primeira", "agentes"])),
 ("Cuidado: nenhuma prova substitui um agente funcionando. Mostre um que você construiu, o que ele faz sozinho e onde pede aprovação.", "x", dict(at=["Cuidado:", "substitui", "construiu,", "sozinho", "aprovação."])),
 ("Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.", "x", dict(at=["CERTIFICAÇÃO", "roadmap"])),
])

# ---- Série "Portfólio de IA" (conselho prático, sem dado externo; exemplos fictícios marcados) · visual toon
VIDEOS["p01-projeto-que-muda-a-entrevista"] = dict(titulo="Certificado mostra que você estudou. Projeto mostra que você resolve.", scenes=[
 ("Certificado mostra que você estudou. Projeto mostra que você resolve. E é o projeto que muda a conversa na entrevista.", "x", dict(at=["Certificado", "estudou.", "Projeto", "resolve.", "entrevista."])),
 ("Passo 1: escolha uma tarefa real e repetitiva. Relatório semanal, planilha de conferência, resposta padrão de e-mail.", "x", dict(at=["Passo", "repetitiva.", "Relatório", "planilha", "e-mail."])),
 ("Passo 2: meça o antes. Quanto tempo leva, quantos erros aparecem, quanta gente depende disso.", "x", dict(at=["Passo", "antes.", "tempo", "erros", "gente"])),
 ("Passo 3: resolva com IA e meça de novo. Sem número, é só uma demonstração bonita.", "x", dict(at=["Passo", "resolva", "novo.", "número,", "bonita."])),
 ("Cuidado: nada de dado real de cliente ou da empresa. Monte uma versão com dados inventados e mostre essa.", "x", dict(at=["Cuidado:", "cliente", "inventados", "mostre"])),
 ("Comente CARREIRA e eu te mando o modelo de projeto pra montar o seu.", "x", dict(at=["CARREIRA", "modelo"])),
])
VIDEOS["p02-o-caso-em-5-linhas"] = dict(titulo="Ninguém lê seu projeto inteiro: escreva o caso em 5 linhas", scenes=[
 ("Ninguém lê o seu projeto inteiro. Leem cinco linhas. Então escreve elas assim.", "x", dict(at=["Ninguém", "cinco", "assim."])),
 ("Linha 1, o problema: o que demorava ou dava erro. Linha 2: o que você fez, em uma frase.", "x", dict(at=["problema:", "erro.", "fez,"])),
 ("Linha 3: a ferramenta, sem enfeite. Linha 4: o resultado medido, de quanto pra quanto.", "x", dict(at=["ferramenta,", "enfeite.", "resultado", "quanto."])),
 ("Linha 5: o que você conferiu. Onde a IA errou e como você pegou o erro. É essa linha que mostra maturidade.", "x", dict(at=["conferiu.", "errou", "pegou", "maturidade."])),
 ("Exemplo: o relatório semanal levava 3 horas. Agora leva 40 minutos, e eu reviso os números antes de enviar.", "x", dict(at=["Exemplo:", "3", "40", "reviso"])),
 ("Comente CARREIRA e eu te mando o modelo de projeto pra montar o seu.", "x", dict(at=["CARREIRA", "modelo"])),
])
VIDEOS["p03-onde-mostrar-o-projeto"] = dict(titulo="Projeto de IA escondido não conta: onde mostrar", scenes=[
 ("Projeto bom escondido no seu computador não conta. Ele precisa estar num lugar que o recrutador veja em dez segundos.", "x", dict(at=["escondido", "conta.", "recrutador", "dez"])),
 ("No LinkedIn: um post com o antes e o depois, e as cinco linhas do caso.", "x", dict(at=["LinkedIn:", "antes", "depois,", "cinco"])),
 ("Se você programa, o código vai no GitHub, com um texto curto explicando como rodar.", "x", dict(at=["programa,", "GitHub,", "rodar."])),
 ("Se não programa, grave um vídeo de um minuto mostrando a ferramenta funcionando. Vale mais que um print.", "x", dict(at=["não", "vídeo", "funcionando.", "print."])),
 ("E no currículo, uma linha com o resultado e o link. Sem link, o recrutador não confere.", "x", dict(at=["currículo,", "resultado", "link.", "confere."])),
 ("Comente CARREIRA e eu te mando o modelo de projeto pra montar o seu.", "x", dict(at=["CARREIRA", "modelo"])),
])

VIDEOS["m04-quem-usa-ia-no-brasil"] = dict(titulo="50 milhões de brasileiros já usam IA. Mas quase sempre os mesmos.", scenes=[
 ("50 milhões de brasileiros já usam IA generativa. Mas quase sempre os mesmos.", "x", dict(at=["50", "brasileiros", "mesmos."])),
 ("É 1 em cada 3 pessoas conectadas. Na classe A, são 69%. Nas classes D e E, só 16%.", "x", dict(at=["1", "69%.", "16%."])),
 ("Com escolaridade é igual: 59% de quem tem ensino superior usa. Com ensino fundamental, 17%.", "x", dict(at=["escolaridade", "59%", "17%."])),
 ("E o uso mais comum ainda é pessoal: 84% de quem usa IA usou pra fins pessoais.", "x", dict(at=["pessoal:", "84%", "pessoais."])),
 ("Ou seja: usar IA no trabalho, com método, ainda é diferencial no Brasil. E dá pra aprender sem pagar nada.", "x", dict(at=["trabalho,", "método,", "diferencial", "nada."])),
 ("Comente CARREIRA e eu te mando o estudo com os números do Brasil.", "x", dict(at=["CARREIRA", "estudo"])),
])

# ---- 24/12 12h40 · GANCHOS v3 (Jorge: "storytelling fraco, seguir as fórmulas virais") · identidade nova (mix-v8)
# Fórmula das referências dele: começar no 70 (cena já em andamento, com "você"), contexto em 3s, puxar pra um lado e virar (snapback),
# pico em 5-10s (número de choque com fonte), re-gancho a cada bloco, sem clímax no meio.
VIDEOS["02-fde-g3"] = dict(titulo="Forward Deployed Engineer: o engenheiro que vai pra dentro do cliente", scenes=[
 ("A empresa comprou a IA. Instalou. E ela ficou ali, parada, sem ninguém usar.", "x", dict(at=[])),
 ("Existe um cargo só pra resolver isso. Em um ano, ele foi de 643 vagas pra mais de 5 mil.", "x", dict(at=[])),
 ("E quase ninguém no Brasil sabe o nome dele: Forward Deployed Engineer. O engenheiro que vai pra dentro do cliente.", "x", dict(at=[])),
 ("Ele senta com o time, entende como o trabalho é feito de verdade e adapta a IA pra aquele caso.", "x", dict(at=[])),
 ("E aqui está a surpresa: ele é metade engenheiro, metade consultor. Programa, mas passa boa parte do tempo conversando com gente.", "x", dict(at=[])),
 ("Quem chega lá costuma vir de engenharia de software, de dados ou de consultoria técnica. E já aparecem vagas remotas abertas pra quem mora no Brasil.", "x", dict(at=[])),
 ("Cuidado com o número: ele é de fora e partiu de uma base pequena. Mas o recado vale: saber programar e saber conversar com cliente, juntos, ficou raro.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra esse cargo.", "x", dict(at=[])),
])
VIDEOS["01a-g3"] = dict(titulo="Já programa? O caminho até engenheiro de IA", scenes=[
 ("Já programa e quer ir pra IA? Então para de tentar treinar um modelo do zero.", "x", dict(at=[])),
 ("O trabalho de verdade é outro: pegar um modelo pronto e fazer ele funcionar com os dados da empresa.", "x", dict(at=[])),
 ("As vagas pedem três coisas: saber usar esses modelos, fazer a IA consultar os documentos antes de responder, e encadear etapas num fluxo.", "x", dict(at=[])),
 ("Mas o que separa uma demonstração de um produto é outra coisa: medir se a IA acertou.", "x", dict(at=[])),
 ("Então monte um assistente sobre documentos públicos e mostre onde ele erra. Esse projeto mostra, na prática, o que você sabe fazer.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar em cada etapa.", "x", dict(at=[])),
])
VIDEOS["01b-g3"] = dict(titulo="Não programa e quer virar engenheiro de IA?", scenes=[
 ("Ninguém vira engenheiro de IA num curso de três meses. Quem chega lá tem, em média, três anos e meio de experiência antes.", "x", dict(at=[])),
 ("Mas dá pra começar do zero, hoje. São três degraus.", "x", dict(at=[])),
 ("Primeiro: lógica e Python básico. Aqui a IA ajuda muito: peça pra ela explicar o erro, não pra te dar o código pronto.", "x", dict(at=[])),
 ("Segundo: dados. Sair da planilha e aprender a consultar uma base de dados.", "x", dict(at=[])),
 ("Terceiro: usar uma IA pronta dentro de um projeto seu, pequeno, que resolva um problema real.", "x", dict(at=[])),
 ("E a parte que ninguém te conta: o seu primeiro cargo provavelmente vai ser de dados ou de desenvolvimento. E tudo bem, é a mesma escada.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o mapa com cursos pra cada degrau.", "x", dict(at=[])),
])
VIDEOS["01c-g3"] = dict(titulo="Não quer programar? O que fazer na era da IA", scenes=[
 ("A IA da sua empresa vai errar. E quem pega o erro não é o programador.", "x", dict(at=[])),
 ("É quem entende do negócio. E esse alguém pode ser você, sem escrever uma linha de código.", "x", dict(at=[])),
 ("Primeiro: seja quem escreve as regras. Como a sua área decide um desconto, uma troca, uma prioridade. Sem isso, a IA inventa.", "x", dict(at=[])),
 ("Segundo: seja quem testa. Monte vinte perguntas reais com a resposta certa e confira se a IA acerta.", "x", dict(at=[])),
 ("Terceiro: seja quem ensina o time a usar. Toda empresa que coloca IA precisa disso.", "x", dict(at=[])),
 ("Só um cuidado: faça isso com as ferramentas que a sua empresa liberou.", "x", dict(at=[])),
 ("Isso já é trabalho com IA, e cabe no seu cargo de hoje. Comente CARREIRA e eu te mando o mapa.", "x", dict(at=[])),
])
VIDEOS["03-agentes-g3"] = dict(titulo="Engenheiro de agentes de IA: quem faz a IA trabalhar sozinha", scenes=[
 ("Você aprendeu a escrever prompt. Só que o mercado já pulou pra próxima habilidade.", "x", dict(at=[])),
 ("86 mil vagas num só ano pediram ela: construir agentes de IA. O cargo é engenheiro de agentes.", "x", dict(at=[])),
 ("A diferença: um chatbot responde. Um agente recebe uma meta, divide em etapas, usa os sistemas da empresa e entrega o resultado.", "x", dict(at=[])),
 ("E a parte difícil não é fazer o agente trabalhar. É decidir onde ele para.", "x", dict(at=[])),
 ("O engenheiro define o que o agente faz sozinho, onde ele pede aprovação de uma pessoa, e como descobrir quando ele errou.", "x", dict(at=[])),
 ("Quem chega lá costuma vir de engenharia de software ou de dados. E essas vagas pagam acima até da média das vagas de IA.", "x", dict(at=[])),
 ("Cuidado com o número: ele é de fora. Mas no Brasil a fatia de vagas que pedem IA mais que triplicou em um ano.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra esse cargo.", "x", dict(at=[])),
])
VIDEOS["04-pm-g3"] = dict(titulo="Gerente de produto de IA: a vaga de IA que não pede programação", scenes=[
 ("Você não programa e acha que ficou de fora da IA? Em 84% das vagas desse cargo, nenhuma linguagem de programação aparece.", "x", dict(at=[])),
 ("O cargo é gerente de produto de IA. Ele decide o que a IA do produto deve fazer, pra quem, e quando ela está boa o suficiente pra lançar.", "x", dict(at=[])),
 ("Só que não é vaga fácil. Num levantamento com mais de 2 mil vagas, o básico de produto aparece em 76% delas.", "x", dict(at=[])),
 ("E tem uma habilidade nova: avaliar a IA. Criar testes que mostram se a resposta está certa antes de chegar no cliente.", "x", dict(at=[])),
 ("Quando a vaga separa obrigatório de desejável, isso cai no obrigatório em 66% das vezes.", "x", dict(at=[])),
 ("A mediana anunciada é de 193 mil dólares por ano, e as vagas pedem uns 5 anos de experiência.", "x", dict(at=[])),
 ("Cuidado: é um levantamento independente, com vagas do mundo todo, a maioria fora do Brasil. Use como direção, não como regra.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra esse cargo.", "x", dict(at=[])),
])
VIDEOS["05-anthropic-g3"] = dict(titulo="Quem trabalha na empresa que faz o Claude? As vagas da Anthropic", scenes=[
 ("Você acha que numa empresa de IA só trabalha cientista? Olha a que faz o Claude.", "x", dict(at=[])),
 ("São 736 vagas abertas. E só 1 em cada 10 é pra pesquisar inteligência artificial.", "x", dict(at=[])),
 ("O resto se espalha por áreas que não são de pesquisa: IA aplicada, produto, finanças, segurança e jurídico.", "x", dict(at=[])),
 ("Um cargo que aparece muito: Applied AI Architect. É quem senta com a empresa cliente e desenha como colocar o Claude no trabalho dela.", "x", dict(at=[])),
 ("Outro cuida do depois: acompanha o cliente até a IA virar uso de verdade no dia a dia.", "x", dict(at=[])),
 ("E tem um time inteiro só pra segurança do uso: define o que pode, o que não pode e investiga abuso.", "x", dict(at=[])),
 ("Agora a má notícia: hoje nenhuma dessas vagas é no Brasil. Mas o recado vale pra cá: a IA abre vaga pra quem sabe explicar, implantar e cuidar, não só pra quem programa.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o mapa com o que estudar pra cada um desses caminhos.", "x", dict(at=[])),
])

# ---- 24/12 13h25 · GANCHOS v3 das outras séries (certificações, mercado, portfólio); corpo igual ao aprovado, abertura reescrita
VIDEOS["c01-g3"] = dict(titulo='Certificações para engenheiro de IA: o roadmap', scenes=[
 ('Você vai gastar meses estudando pra uma certificação de IA. Então escolhe a certa, porque uma delas já saiu de linha.', "x", dict(at=[])),
 ('Nos Estados Unidos, as vagas que pedem certificação de IA cresceram 450% em seis meses. Esse é o roadmap pra engenheiro de IA.', "x", dict(at=[])),
 ('Antes de escolher a prova, olhe as vagas que você quer: elas dizem qual nuvem pedem. As três grandes são Azure, Google Cloud e AWS.', "x", dict(at=[])),
 ('Degrau 1, fundamentos: a AI-901 da Microsoft ou a AI Practitioner da AWS.', "x", dict(at=[])),
 ('Degrau 2, quem constrói: a AI-103 da Microsoft, que substituiu a AI-102, a certificação de IA que mais cresceu em vagas. Ou a Machine Learning Engineer Associate da AWS.', "x", dict(at=[])),
 ('Degrau 3: a Professional Machine Learning Engineer do Google, pra quem já coloca modelos em produção.', "x", dict(at=[])),
 ('Cuidado: a Machine Learning Specialty da AWS saiu de linha, e as vagas que pediam ela caíram 86%. Não estude pra prova que acabou.', "x", dict(at=[])),
 ('Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.', "x", dict(at=[])),
])
VIDEOS["c02-g3"] = dict(titulo='Forward Deployed Engineer: o roadmap de certificações', scenes=[
 ('Quer virar Forward Deployed Engineer e está procurando a certificação? Para: ela não existe.', "x", dict(at=[])),
 ('Mas existe um caminho, e ele começa pela nuvem que mais aparece nas vagas.', "x", dict(at=[])),
 ('Olhe as vagas que você quer e veja qual nuvem elas pedem. As três grandes são Azure, Google Cloud e AWS.', "x", dict(at=[])),
 ('Degrau 1: uma certificação de arquitetura de nuvem, como a Solutions Architect Associate da AWS ou a equivalente da sua nuvem.', "x", dict(at=[])),
 ('Degrau 2: IA aplicada, com a AI-103 da Microsoft ou a Machine Learning Engineer Associate da AWS.', "x", dict(at=[])),
 ('Degrau 3, o que nenhuma prova dá: um caso real com cliente, do problema até o resultado.', "x", dict(at=[])),
 ('Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.', "x", dict(at=[])),
])
VIDEOS["c03-g3"] = dict(titulo='Certificação de IA sem programar: o roadmap', scenes=[
 ('Você não programa e acha que certificação de IA não é pra você? Tem uma que custa 99 dólares e não pede nenhuma linha de código.', "x", dict(at=[])),
 ('Ela é o primeiro degrau desse roadmap: a Generative AI Leader, do Google. Prova de noventa minutos, e a preparação oficial é gratuita.', "x", dict(at=[])),
 ('Se a sua empresa usa outra nuvem, as equivalentes são a AI Practitioner da AWS e a AI-901 da Microsoft.', "x", dict(at=[])),
 ('Degrau 2: escolha a nuvem pelo mercado. Olhe as vagas da sua área e veja qual elas pedem: Azure, Google Cloud ou AWS.', "x", dict(at=[])),
 ('Degrau 3: aplique num processo real da sua área e mostre o antes e o depois. Certificado sem uso vira enfeite.', "x", dict(at=[])),
 ('Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.', "x", dict(at=[])),
])
VIDEOS["c04-g3"] = dict(titulo='Governança de IA: a certificação que é sobre risco', scenes=[
 ('A certificação de IA mais cara desse roadmap não ensina nada de tecnologia. Ela é sobre risco, e custa quase 800 dólares.', "x", dict(at=[])),
 ('Degrau 1: entender o básico de IA, com a Generative AI Leader do Google ou a AI Practitioner da AWS.', "x", dict(at=[])),
 ('Degrau 2: a AIGP, da IAPP, a associação internacional de profissionais de privacidade. Ela mostra que você sabe governar o uso de IA numa empresa.', "x", dict(at=[])),
 ('A prova custa 649 dólares pra associado e 799 pra quem não é, e o certificado vale por dois anos.', "x", dict(at=[])),
 ('Quem mais aproveita: jurídico, compliance, privacidade e auditoria. Se a sua área já cuida de LGPD, esse é o próximo passo natural.', "x", dict(at=[])),
 ('Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.', "x", dict(at=[])),
])
VIDEOS["c05-g3"] = dict(titulo='Certificações para agentes de IA: o roadmap', scenes=[
 ('Todo mundo está estudando prompt. As vagas já estão pedindo outra coisa: agentes de IA. Foram 86 mil num só ano.', "x", dict(at=[])),
 ('Esse é o roadmap de certificações pra chegar nelas.', "x", dict(at=[])),
 ('Degrau 1, fundamentos: a AI-901 da Microsoft ou a AI Practitioner da AWS.', "x", dict(at=[])),
 ('Degrau 2: a AI-103 da Microsoft, que leva agentes no próprio nome: AI Apps and Agents Developer.', "x", dict(at=[])),
 ('Ou a Generative AI Developer Professional da AWS: prova de três horas, 300 dólares, e agentes estão no conteúdo.', "x", dict(at=[])),
 ('Degrau 3: a Claude Certified Architect, a primeira certificação técnica da Anthropic. Ela é pra quem constrói aplicações com o Claude, agentes e MCP.', "x", dict(at=[])),
 ('Cuidado: nenhuma prova substitui um agente funcionando. Mostre um que você construiu, o que ele faz sozinho e onde pede aprovação.', "x", dict(at=[])),
 ('Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.', "x", dict(at=[])),
])
VIDEOS["m01-g3"] = dict(titulo='As vagas que pedem IA quase triplicaram no Brasil', scenes=[
 ('Se você sentiu que está mais difícil achar vaga, não é impressão: em 2025, o Brasil abriu menos vagas em quase tudo.', "x", dict(at=[])),
 ('Menos num tipo. As vagas que pedem IA quase triplicaram.', "x", dict(at=[])),
 ('Eram 1,1% dos anúncios em 2024. Em 2025, viraram 3,6%. Quase 119 mil vagas a mais em um ano.', "x", dict(at=[])),
 ('E não é só vaga de programador. A PwC dividiu as profissões em quatro grupos, do mais exposto à IA ao menos exposto.', "x", dict(at=[])),
 ('O grupo mais exposto teve 2,5 milhões de vagas em 2025. Quatro vezes mais que o grupo menos exposto.', "x", dict(at=[])),
 ('Cuidado: todos os grupos perderam vagas de 2024 pra 2025. Ou seja: tem menos vaga no geral, e uma fatia maior delas pede IA.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o estudo com os números do Brasil.', "x", dict(at=[])),
])
VIDEOS["m02-g3"] = dict(titulo='Seu cargo tem o mesmo nome, mas pede outras habilidades', scenes=[
 ('O seu cargo pode ter o mesmo nome de quatro anos atrás. Mas o que ele pede mudou, e muito.', "x", dict(at=[])),
 ('Nas profissões mais expostas à IA, cada cargo ganhou, em média, 314 habilidades novas em quatro anos. Nas menos expostas, foram 88.', "x", dict(at=[])),
 ('No Brasil, as habilidades das profissões mais expostas mudam mais que o dobro das menos expostas.', "x", dict(at=[])),
 ('E o que entra de novo não é só técnico. No mundo, as tarefas novas dessas funções têm duas vezes e meia mais chance de depender de empatia, julgamento e criatividade.', "x", dict(at=[])),
 ('Na prática: a IA assume parte da rotina, e cobra de você a parte que ela não faz.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o estudo com os números do Brasil.', "x", dict(at=[])),
])
VIDEOS["m03-g3"] = dict(titulo='Vaga de júnior pedindo sênior não é impressão sua', scenes=[
 ('Vaga de júnior pedindo experiência de sênior? Não é impressão sua. Esse tipo de vaga cresceu 35% desde 2019.', "x", dict(at=[])),
 ('Nos setores mais expostos à IA, o número total de vagas de início de carreira parou de crescer. Mas as que já pedem competência de nível sênior aumentaram.', "x", dict(at=[])),
 ('A leitura do estudo: as empresas vão ter que preparar gente pra decisões mais complexas muito mais cedo.', "x", dict(at=[])),
 ('E tem prêmio pra quem chega lá. Nos empregos em que a IA exige mais especialização, os salários sobem 42% a mais.', "x", dict(at=[])),
 ('O que fazer: não espere a empresa te dar o primeiro projeto com IA. Leve um resolvido.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o estudo com os números do Brasil.', "x", dict(at=[])),
])
VIDEOS["m04-g3"] = dict(titulo='50 milhões de brasileiros já usam IA. Mas quase sempre os mesmos.', scenes=[
 ('50 milhões de brasileiros já usam IA generativa. Parece muito, até você ver quem são.', "x", dict(at=[])),
 ('É 1 em cada 3 pessoas conectadas. Na classe A, são 69%. Nas classes D e E, só 16%.', "x", dict(at=[])),
 ('Com escolaridade é igual: 59% de quem tem ensino superior usa. Com ensino fundamental, 17%.', "x", dict(at=[])),
 ('E o uso mais comum ainda é pessoal: 84% de quem usa IA usou pra fins pessoais.', "x", dict(at=[])),
 ('Ou seja: usar IA no trabalho, com método, ainda é diferencial no Brasil. E dá pra aprender sem pagar nada.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o estudo com os números do Brasil.', "x", dict(at=[])),
])
VIDEOS["p01-g3"] = dict(titulo='Certificado mostra que você estudou. Projeto mostra que você resolve.', scenes=[
 ('Você fez o curso, pegou o certificado, e a entrevista não mudou nada. Sabe por quê?', "x", dict(at=[])),
 ('Certificado mostra que você estudou. Projeto mostra que você resolve.', "x", dict(at=[])),
 ('Passo 1: escolha uma tarefa real e repetitiva. Relatório semanal, planilha de conferência, resposta padrão de e-mail.', "x", dict(at=[])),
 ('Passo 2: meça o antes. Quanto tempo leva, quantos erros aparecem, quanta gente depende disso.', "x", dict(at=[])),
 ('Passo 3: resolva com IA e meça de novo. Sem número, é só uma demonstração bonita.', "x", dict(at=[])),
 ('Cuidado: nada de dado real de cliente ou da empresa. Monte uma versão com dados inventados e mostre essa.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o modelo de projeto pra montar o seu.', "x", dict(at=[])),
])
VIDEOS["p02-g3"] = dict(titulo='Ninguém lê seu projeto inteiro: escreva o caso em 5 linhas', scenes=[
 ('O recrutador não vai ler o seu projeto inteiro. Vai ler cinco linhas. Então escreve elas assim.', "x", dict(at=[])),
 ('Linha 1, o problema: o que demorava ou dava erro. Linha 2: o que você fez, em uma frase.', "x", dict(at=[])),
 ('Linha 3: a ferramenta, sem enfeite. Linha 4: o resultado medido, de quanto pra quanto.', "x", dict(at=[])),
 ('Linha 5: o que você conferiu. Onde a IA errou e como você pegou o erro. É essa linha que mostra maturidade.', "x", dict(at=[])),
 ('Exemplo: o relatório semanal levava 3 horas. Agora leva 40 minutos, e eu reviso os números antes de enviar.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o modelo de projeto pra montar o seu.', "x", dict(at=[])),
])
VIDEOS["p03-g3"] = dict(titulo='Projeto de IA escondido não conta: onde mostrar', scenes=[
 ('Você fez um projeto ótimo com IA e ninguém viu. Então, pro mercado, ele não existe.', "x", dict(at=[])),
 ('Ele precisa estar num lugar que o recrutador veja em dez segundos.', "x", dict(at=[])),
 ('No LinkedIn: um post com o antes e o depois, e as cinco linhas do caso.', "x", dict(at=[])),
 ('Se você programa, o código vai no GitHub, com um texto curto explicando como rodar.', "x", dict(at=[])),
 ('Se não programa, grave um vídeo de um minuto mostrando a ferramenta funcionando. Vale mais que um print.', "x", dict(at=[])),
 ('E no currículo, uma linha com o resultado e o link. Sem link, o recrutador não confere.', "x", dict(at=[])),
 ('Comente CARREIRA e eu te mando o modelo de projeto pra montar o seu.', "x", dict(at=[])),
])

# ---- 24/12 13h35 · Série nova "IA no trabalho, sem passar vergonha" (Jorge: "tá muito tapa na cara, pode fazer mais") · sem número de fora, só método
VIDEOS["n01-ia-no-curriculo"] = dict(titulo="'Conhecimento em IA' no currículo não adianta", scenes=[
 ("Você escreveu conhecimento em IA no currículo. O recrutador leu e não sentiu nada.", "x", dict(at=[])),
 ("Porque todo mundo escreveu a mesma coisa. Essa linha não prova o que você sabe fazer.", "x", dict(at=[])),
 ("Troca por três coisas. Primeiro: a tarefa. O que você fazia que demorava ou dava erro.", "x", dict(at=[])),
 ("Segundo: o que você fez com IA, em uma frase, sem enfeite.", "x", dict(at=[])),
 ("Terceiro: o resultado medido. De quanto pra quanto.", "x", dict(at=[])),
 ("Exemplo: reduzi o fechamento do relatório mensal de dois dias pra quatro horas, revisando os números antes de enviar.", "x", dict(at=[])),
 ("Só um cuidado: número inventado cai na primeira pergunta da entrevista. Use o que você mediu.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o modelo dessa linha pra adaptar.", "x", dict(at=[])),
])
VIDEOS["n02-como-voce-usa-ia"] = dict(titulo="A pior resposta pra 'como você usa IA?' na entrevista", scenes=[
 ("Na entrevista vão te perguntar: como você usa IA no trabalho? E a pior resposta é: uso pra tudo.", "x", dict(at=[])),
 ("Quem responde assim parece que não confere nada. A resposta boa tem três partes.", "x", dict(at=[])),
 ("Primeira: uma tarefa específica. Por exemplo: uso pra montar a primeira versão do relatório.", "x", dict(at=[])),
 ("Segunda: como você confere. Onde a IA costuma errar e o que você revisa sempre.", "x", dict(at=[])),
 ("Terceira: o que mudou. Tempo, erro ou qualidade, com número se você tiver.", "x", dict(at=[])),
 ("E se a empresa não libera IA, diga isso e conte o que você faz nos seus estudos. Mentir aqui custa caro.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o roteiro dessa resposta.", "x", dict(at=[])),
])
VIDEOS["n03-nao-entregue-o-que-a-ia-fez"] = dict(titulo="Pedir tudo pra IA e entregar: o jeito de se queimar no trabalho", scenes=[
 ("Você pede pra IA fazer o trabalho inteiro, cola o resultado e entrega. É assim que se queima no trabalho.", "x", dict(at=[])),
 ("Porque o erro que ela comete sai com o seu nome. O jeito certo divide o trabalho em três.", "x", dict(at=[])),
 ("Um: a IA faz o rascunho. A primeira versão, a estrutura, as opções.", "x", dict(at=[])),
 ("Dois: você confere. Número, nome, data e tudo que veio sem fonte.", "x", dict(at=[])),
 ("Três: você decide. O que entra, o que sai e o que vai pro seu chefe.", "x", dict(at=[])),
 ("Quem faz assim entrega mais rápido e não passa vergonha. Quem pula o passo dois descobre do pior jeito.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando a lista do que conferir sempre.", "x", dict(at=[])),
])
VIDEOS["n04-seu-chefe-quer-saber-o-que-mudou"] = dict(titulo="Seu chefe não quer saber se você usa IA", scenes=[
 ("Seu chefe não quer saber se você usa IA. Ele quer saber o que mudou.", "x", dict(at=[])),
 ("Dizer que fez com IA não impressiona ninguém. Às vezes até levanta suspeita.", "x", dict(at=[])),
 ("Mostre três números. O tempo: quanto levava e quanto leva agora.", "x", dict(at=[])),
 ("O erro: quantas correções voltavam antes e quantas voltam hoje.", "x", dict(at=[])),
 ("E o alcance: o que você passou a entregar que antes não cabia na semana.", "x", dict(at=[])),
 ("Só faça isso com ferramenta que a empresa liberou. Resultado bom com ferramenta proibida vira problema.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando o modelo pra apresentar isso.", "x", dict(at=[])),
])
VIDEOS["n05-uma-ferramenta-so"] = dict(titulo="Pare de testar ferramenta de IA nova toda semana", scenes=[
 ("Você testa uma ferramenta de IA nova toda semana e não domina nenhuma. Para.", "x", dict(at=[])),
 ("Quem se destaca não é quem conhece mais ferramentas. É quem resolve mais problemas com uma.", "x", dict(at=[])),
 ("Escolha uma só. De preferência, a que a sua empresa já liberou.", "x", dict(at=[])),
 ("Depois escolha três tarefas que você repete toda semana e resolva as três com ela.", "x", dict(at=[])),
 ("Em um mês, você sabe onde ela acerta, onde ela erra e quando não vale usar.", "x", dict(at=[])),
 ("Isso é o que aparece na entrevista. Lista de ferramenta, qualquer um tem.", "x", dict(at=[])),
 ("Comente CARREIRA e eu te mando as tarefas pra começar.", "x", dict(at=[])),
])
