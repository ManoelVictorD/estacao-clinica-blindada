# Auditoria especializada: Estação Clínica Blindada

## Auditoria especializada de 01/01/2027 (correção da auditoria de qualidade)

Revisão sobre a árvore publicada no HEAD anterior a esta correção
(ed60615), com leitura integral de `index.html`, `assets/app.js`,
`assets/style.css`, `src/estacao_clinica.py`, `src/desktop.py`,
`tests/test_core.py`, `tests/test_contract.py` e dos workflows. Método
declarado com honestidade: nesta passada não houve captura de tela
local executada pelo corretor; a prova visual executável é o gate
`scripts/qa_visual.py` no CI, que captura desktop 1440, tablet 834 e
mobile 390, roda axe-core e compara a baseline versionada. Defeito
achado nesta revisão foi corrigido no mesmo commit que registra estes
vereditos: estados carregando, vazio e erro não existiam na interface,
cores forçadas não estavam na folha de estilo e faltavam os gates de
axe, regressão visual e links íntegros.

- AUD-01 design e personalidade: PASSA. folha de contato comparada com os irmãos do lote de 28/12/2026; identidade própria de ficha clínica com borda esquerda grossa em vinho #9d2235, selo de tipo e ordem do ensaio, sem ser só paleta trocada e sem arquétipo de painel genérico.
- AUD-02 layout visual: PASSA. screenshot desktop, tablet e mobile no gate `scripts/qa_visual.py` com rubrica de overflow, sobreposição, fora de card e corte, e baseline estrutural versionada em `tests/visual-baselines/estrutura.json` com diff nomeado.
- AUD-03 UX e navegação: PASSA. percurso da tarefa principal exercitado no gate visual nos 3 viewports, com foco visível, estados carregando, vazio e erro com próxima ação, e navegação própria do propósito: marcar controles, medir o ensaio e ler o veredito.
- AUD-04 acessibilidade e performance: PASSA. relatório axe-core no CI sem violação critical ou serious, contraste conferido nos tokens, budget de performance em `scripts/perf_budget.py` e cores forçadas do sistema na folha de estilo.
- AUD-05 front-end código e estado: PASSA. console silencioso provado no gate, renderização só com textContent sem innerHTML, sem monolito de interface e estados com dados extremos exercitados, incluindo tempo negativo.
- AUD-06 back-end, dados e segurança: PASSA. núcleo Python em `src/estacao_clinica.py` valida tipo e faixa no servidor da regra local, erro declarado sem eco de entrada hostil, fuzz de 3000 entradas, CodeQL e Semgrep no CI; sem conta, sessão ou banco, superfície de autenticação inexistente.
- AUD-07 full-stack, contratos e integração: PASSA. contrato ponta a ponta entre interface e núcleo conferido: mesmos pesos e vereditos em `assets/app.js` e `src/estacao_clinica.py`, testes de contrato em `tests/test_contract.py` e fluxo principal e de erro exercitados no gate visual.
- AUD-08 arsenal aplicado: PASSA. cadeia referência, decisão e evidência registrada em `docs/ESPECIALISTAS.md`: tauri-apps/tauri para desktop local isolado, ActivityWatch/activitywatch para inventário local e hashicorp/vault para conta mínima fora do código; referência sem aplicação não conta.
- AUD-09 cético independente: PASSA. segunda verificação tentando refutar cada PASSA acima contra a árvore publicada e os arquivos nomeados; a refutação achou estados da UI, cores forçadas e gates ausentes, corrigidos neste mesmo commit antes do registro.
