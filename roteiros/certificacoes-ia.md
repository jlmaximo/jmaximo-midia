# Série "Certificações da IA": roadmap por profissão (v2, 24/12/2026)

Pedido do Jorge: série sobre certificações para as profissões que falamos. Ajuste (24/12): "tem que ser um roadmap
falando de nomes sim, e talvez trazendo algum dado do que o pessoal mais pede".
Formato: gancho com dado → degrau 1, 2, 3 com o nome das certificações → cuidado → CTA.
Visual (escolha do Jorge, no sentido de edição): edição estilo Vox (recortes de papel, marca-texto, grão) +
papercraft + plano-sequência. Cada degrau aparece como recorte com o nome da certificação marcado de amarelo.
Palavra do CTA: **CERTIFICAÇÃO** (proposta; trocar por CARREIRA se preferir manter uma só).

Os mesmos textos estão em `cenas.py` (chaves `c01`…`c04`), prontos para narrar.

## C01 · Engenheiro(a) de IA: o roadmap de certificações
1. Nos Estados Unidos, as vagas que pedem certificação de IA cresceram 450% em seis meses. Esse é o roadmap pra engenheiro de IA.
2. No Brasil, a nuvem que mais aparece com certificação nas vagas é a Azure: mais de 4 mil no LinkedIn. Depois vêm Google Cloud e AWS.
3. Degrau 1, fundamentos: a AI-901 da Microsoft ou a AI Practitioner da AWS.
4. Degrau 2, quem constrói: a AI-103 da Microsoft, que substituiu a AI-102, a certificação de IA que mais cresceu em vagas. Ou a Machine Learning Engineer Associate da AWS.
5. Degrau 3: a Professional Machine Learning Engineer do Google, pra quem já coloca modelos em produção.
6. Cuidado: a Machine Learning Specialty da AWS saiu de linha, e as vagas que pediam ela caíram 86%. Não estude pra prova que acabou.
7. Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.

## C02 · Forward Deployed Engineer: o roadmap
1. Não existe certificação de Forward Deployed Engineer. Mas existe um caminho, e ele começa pela nuvem que mais aparece nas vagas.
2. No Brasil, as vagas que pedem certificação citam mais a Azure: mais de 4 mil no LinkedIn. Depois vêm Google Cloud e AWS.
3. Degrau 1: uma certificação de arquitetura de nuvem, como a Solutions Architect Associate da AWS ou a equivalente da sua nuvem.
4. Degrau 2: IA aplicada, com a AI-103 da Microsoft ou a Machine Learning Engineer Associate da AWS.
5. Degrau 3, o que nenhuma prova dá: um caso real com cliente, do problema até o resultado.
6. Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.

## C03 · Não programa: o roadmap sem código
1. Tem certificação de IA que custa 99 dólares e não pede nenhuma linha de código. E ela é o primeiro degrau desse roadmap.
2. Degrau 1: a Generative AI Leader, do Google. Prova de noventa minutos, e a preparação oficial é gratuita.
3. Se a sua empresa usa outra nuvem, as equivalentes são a AI Practitioner da AWS e a AI-901 da Microsoft.
4. Degrau 2: escolha a nuvem pelo mercado. No Brasil, a Azure é a que mais aparece com certificação nas vagas do LinkedIn.
5. Degrau 3: aplique num processo real da sua área e mostre o antes e o depois. Certificado sem uso vira enfeite.
6. Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.

## C04 · Governança de IA: o roadmap
1. Existe uma certificação de IA que nem é sobre tecnologia: é sobre risco. E ela custa quase 800 dólares.
2. Degrau 1: entender o básico de IA, com a Generative AI Leader do Google ou a AI Practitioner da AWS.
3. Degrau 2: a AIGP, da IAPP, a associação internacional de profissionais de privacidade. Ela mostra que você sabe governar o uso de IA numa empresa.
4. A prova custa 649 dólares pra associado e 799 pra quem não é, e o certificado vale por dois anos.
5. Quem mais aproveita: jurídico, compliance, privacidade e auditoria. Se a sua área já cuida de LGPD, esse é o próximo passo natural.
6. Comente CERTIFICAÇÃO e eu te mando o roadmap com os links oficiais.

## Dados usados e de onde vêm (mostrar a fonte na tela, como etiqueta de recorte)
- **+450% em 6 meses (EUA):** vagas semanais que citam certificação de IA, 112 → 616, de jan a jul/2026; AI-102 foi a que mais cresceu (68 → 561, +725%); AWS ML Specialty caiu 86% (626 → 90). Fonte: CertDemand, "The Certification Job Market: H1 2026", 07/07/2026 — vagas dos EUA via API da Adzuna, 3 certificações de IA acompanhadas. https://certdemand.com/reports/certification-job-market-h1-2026
  Etiqueta sugerida: "vagas nos EUA que citam certificação de IA · jan → jul/2026 · CertDemand".
- **Brasil, LinkedIn:** vagas com certificação: Azure +4.000, Google Cloud +3.000, AWS +2.000 (contagem de 03/11/2026, filtro Brasil). Fonte: Casa do Dev, 03/11/2026 — método pouco detalhado; os números são "mais de". https://casado.dev/cloud/aws-vs-azure-vs-google-cloud-qual-certificacao-2026
  Etiqueta sugerida: "vagas no LinkedIn Brasil citando certificação · nov/2026 · via Casa do Dev". Ideal: refazer a contagem no LinkedIn antes de publicar.
- AWS ML Specialty: último dia de prova 31/03/2026 — https://aws.amazon.com/certification/certified-machine-learning-specialty/
- AWS AI Practitioner e ML Engineer Associate — https://aws.amazon.com/blogs/training-and-certification/big-news-aws-expands-ai-certification-portfolio-and-updates-security-certification
- Microsoft: AI-102 aposentada em 30/06/2026; sucessora AI-103; AI-900 → AI-901 — https://learn.microsoft.com/en-us/credentials/retired-certification-exams e https://www.pearsonvue.com/us/en/microsoft/updates.html
- Google Generative AI Leader: 90 min, US$ 99, preparação gratuita — https://cloud.google.com/learn/certification/generative-ai-leader
- IAPP AIGP: US$ 649 (associado) / US$ 799; validade de 2 anos — https://store.iapp.org/aigp-exam/ e https://iapp.org/certify/aigp-candidate-handbook

## Pendências
- O dado de +450% é dos EUA e cobre só 3 certificações; o texto diz "nos Estados Unidos". O do Brasil vem de um blog com método curto: vale refazer a contagem no LinkedIn.
- Confirmar nas páginas oficiais: AI-103 e AI-901 disponíveis no Brasil; se a ML Engineer Associate trocou de versão (fonte não oficial fala em 28/09/2026). O texto cita só o nome, sem código de versão.
- Google Professional ML Engineer e AWS Solutions Architect Associate: confirmar que seguem ativas.
- Pronúncia: "AI-102/103/901" → "ei ai cento e dois / cento e três / novecentos e um"; "AIGP" → "a i gê pê"; "IAPP" → "i a pê pê"; 450%, 86%, 99, 649, 799, 800, 4 mil por extenso.
