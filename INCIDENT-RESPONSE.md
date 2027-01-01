# Resposta a incidente: Estação Clínica Blindada

Escopo: vitrine estática no GitHub Pages, núcleo Python local em `src/`,
aplicativo desktop Tkinter e workflows do GitHub Actions. A ferramenta
não guarda dado de paciente, não pede senha e não faz rede a partir da
página. Incidente aqui é integridade do que foi publicado, segredo
commitado por engano, dependência de teste comprometida ou veredito da
regra de isolamento errado a ponto de induzir decisão clínica
operacional equivocada.

## Abertura e contenção

1. Confirmar o alcance: Pages, repositório, workflows ou regra em
   `src/estacao_clinica.py`. Registrar data, hora e o HEAD afetado.
2. Se a vitrine publicada estiver errada ou adulterada, republicar a
   partir do último HEAD verde conhecido e conferir título e
   `.well-known/security.txt` ao vivo.
3. Se houver segredo exposto, rotacionar o segredo antes de qualquer
   outra coisa. Segredo que apareceu em commit público é tratado como
   vazado, mesmo depois da remoção do arquivo.
4. Se o veredito estiver errado, corrigir a regra e a interface na
   mesma passada, com teste que reproduz o caso antes da correção em
   `tests/test_core.py`. Nunca ajustar só o texto da tela.

## Correção e reverificação

5. Re-verificar CI no HEAD novo, Pages ao vivo, alertas de Dependabot,
   secret scanning e code scanning abertos.
6. Rodar o ensaio de restauração de exemplo e conferir que o tempo
   medido continua sendo exibido como desconhecido quando não há
   ensaio, nunca como zero.
7. Registrar o ocorrido no CHANGELOG e neste arquivo, com causa e
   prevenção adotada. Nenhum incidente se encerra só com alerta.

Canal de reporte: ver [SECURITY.md](SECURITY.md).

## Comunicação de incidente com dado pessoal

Critério do catálogo, fonte LGPD, Lei 13.709/2018, artigo 48, e
Resolução CD/ANPD 15/2024.

1. Ao conhecer incidente de segurança, avaliar na mesma passada se há
   dado pessoal envolvido e risco ou dano relevante aos titulares.
   Neste produto: nenhum dado pessoal é enviado; as marcações da
   estação ficam na memória da página ou do processo desktop.
2. Se o critério legal se aplicar, comunicar a ANPD e os titulares em
   até três dias úteis do conhecimento, com a natureza dos dados, os
   titulares afetados, as medidas adotadas e o canal de contato.
3. Registrar todo incidente, comunicado ou não, com data, avaliação,
   decisão e prova, e guardar o registro por no mínimo cinco anos.
4. Sem dado pessoal envolvido, o registro declara isso com a prova da
   avaliação, em vez de silenciar o incidente.

## Comando de incidente

Comandante do incidente: Manoel Victor Duarte, que decide retirar uma
versão de circulação, reverter a vitrine ou declarar o fim. Operações:
o mantenedor, reproduzindo o caso só com dado sintético de estação,
corrigindo a regra em `src/estacao_clinica.py` e a interface em
`assets/app.js` quando as duas espelham a mesma regra, e rodando a
suíte antes de republicar. Comunicação: o mantenedor, avisando quem
relatou, com crédito se a pessoa quiser, e orientando quem colou dado
sensível de estação a apagar relatórios gerados na janela afetada.

Contenção é parar de distribuir a versão defeituosa e republicar do
commit íntegro; reversão prova-se com o caso sintético voltando ao
veredito certo, console silencioso e página publicada lida ao vivo
como visitante antes de o caso ser dado como resolvido.
