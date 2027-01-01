# Runbook de operação: Estação Clínica Blindada

Quem opera: mantenedor único. O produto é a vitrine estática no
GitHub Pages, o núcleo Python local em `src/estacao_clinica.py` e o
aplicativo desktop Tkinter em `src/desktop.py`. Não há servidor
próprio, banco nem conta de usuário para administrar, e nada aqui toca
o equipamento clínico: a ferramenta inventaria a estação e ensaia a
volta, nunca comanda o aparelho.

## Subida da vitrine e do desktop

Publicação é o workflow `.github/workflows/pages.yml` a cada push na
main, montando `_site/` com `index.html`, `assets/` e
`.well-known/security.txt`. Antes de subir, rode
`python -m unittest discover -s tests`, `python scripts/quality.py` e
`python3 scripts/check-links.py --self-test` na raiz. O desktop roda
local com `python src/desktop.py` em máquina com Tkinter; confira que
os seis controles aparecem com os mesmos rótulos da vitrine e que o
botão de conferir responde sem abrir rede nenhuma.

## Saúde e sinais que importam

Uptime horário em `.github/workflows/uptime.yml` confere a página e o
security.txt publicados. Na estação, saúde é o ensaio de restauração
com tempo medido: tempo de volta desconhecido, exibido como
desconhecido e nunca como zero, é sinal de backup sem prova. Validade
da fonte até 2027-06-30 com gate de frescor em
`.github/workflows/frescor.yml`: fonte vencida reprova alto e pede
revisão da fonte, nunca prorrogação no escuro. Console da vitrine
silencioso é gate em `scripts/console_check.py`; erro de console novo
é regressão, não ruído.

## Diagnóstico de incidente

Página fora do ar: veja o run de Pages e o de uptime, depois o título
servido e o security.txt ao vivo. Veredito estranho: reproduza com
marcação sintética dos seis controles e compare `assets/app.js` com
`src/estacao_clinica.py`, porque as duas superfícies espelham a mesma
regra e divergência entre elas é o defeito clássico deste produto.
Tempo de ensaio rejeitado: valor negativo ou não numérico cai no
estado de erro com recuperação, por desenho. Link morto na vitrine:
`python3 scripts/check-links.py --retries 3` nomeia o destino; URL de
canário é reconhecida e nunca acessada.

## Rollback

Reverter é republicar a versão anterior: reverta o commit na main e o
Pages sobe a árvore revertida; o drill em `scripts/drill_rollback.py`
mede esse caminho no CI com RTO registrado. Desktop ruim: volte ao
commit anterior de `src/desktop.py` e confirme os seis rótulos antes
de deixar a estação sozinha. Nunca deixe a equipe clínica sem a lista
de controles em papel enquanto o rollback não termina: a ordem do
ensaio, isolar, restaurar em bancada, medir o tempo e assinar o
relatório, vale sem a ferramenta.

## Escalação e contatos

Incidente de segurança pelo relato privado do GitHub Security;
falha de operação vira issue de alerta do uptime com o run nomeado.
Quem recebe o alerta é o mantenedor, Manoel Victor Duarte, que decide
retirar uma versão de circulação. Prazo de resposta: próxima janela
de trabalho, com o estado registrado na issue até fechar. Detalhe de
comando de incidente e comunicação LGPD em `INCIDENT-RESPONSE.md`.
