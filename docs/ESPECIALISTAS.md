# Especialistas e arsenal aplicado: estacao-clinica-blindada

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| tauri-apps/tauri | Desktop local leve e isolado como referência de forma | src/desktop.py local, sem tocar no equipamento |
| ActivityWatch/activitywatch (A108) | Inventário local do que roda na estação, com dado na máquina | src/estacao_clinica.py |
| hashicorp/vault | Segredo e conta mínima fora do código e da rotina diária | controle contas_minimas em src/estacao_clinica.py |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.


## Vereditos ESP-01 a ESP-21 (correção de 01/01/2027)

Cadeia referência, decisão e evidência por disciplina, amarrada à
árvore publicada no HEAD anterior a esta correção (ed60615) e
revalidada nesta passada. Push novo invalida o veredito afetado.

- ESP-01 Produto e requisitos: PASSA. dor nomeada e recorte declarado: estação clínica sem prova de isolamento e sem ensaio medido, com fonte CAISM-Unicamp e validade até 2027-06-30 no README.
- ESP-02 Arquitetura de software: PASSA. núcleo puro testável em `src/estacao_clinica.py` com bordas finas de interface web e desktop; evidência na suíte `tests/test_core.py`.
- ESP-03 UX, UI e design system: PASSA. identidade própria de ficha clínica com tokens, sem arquétipo repetido; evidência em `assets/style.css` e no gate visual de três larguras.
- ESP-04 Front-end: PASSA. DOM só com textContent, console silencioso, foco visível e estados carregando, vazio e erro; evidência em `scripts/qa_visual.py`.
- ESP-05 Back-end e API: PASSA. sem servidor próprio; a validação de tipo e faixa fica no núcleo Python testado, com erro declarado e fuzz de 3000 entradas.
- ESP-06 Dados e BI: PASSA. dado com fonte, data, validade e frescor que reprova ao vencer; campo não publicado nunca vira zero inventado e tempo sem ensaio fica desconhecido.
- ESP-07 Mobile e PWA: PASSA. matriz de larguras desktop 1440, tablet 834 e mobile 390 sem rolagem horizontal e estados completos no gate visual.
- ESP-08 Desktop: PASSA. aplicativo Tkinter local em `src/desktop.py` espelhando os seis controles do núcleo, sem tocar no equipamento e sem rede.
- ESP-09 IoT e embarcado: N/A. sem firmware nem aparelho comandado neste produto; a estação é inventariada, nunca operada pela ferramenta.
- ESP-10 Cloud, DevOps e SRE: PASSA. Pages com uptime horário, runbook de operação específico em `docs/RUNBOOK.md`, actions por SHA com actions.lock e drill de rollback.
- ESP-11 Segurança ofensiva: PASSA. fuzz de entrada hostil, DAST ZAP baseline na vitrine e suíte adversária da superfície; achado de scanner corrigido na causa.
- ESP-12 Segurança defensiva e AppSec: PASSA. CodeQL e Semgrep, segredos em histórico com Gitleaks e TruffleHog, Dependabot e push protection conferidos.
- ESP-13 Privacidade, LGPD e governança: PASSA. sem coleta e sem dado pessoal persistido; `PRIVACY.md` declara o recorte e a marcação da estação fica na memória da página.
- ESP-14 QA e testes: PASSA. matriz A65 em `docs/TESTES.md` com unidade, contrato, fuzz, mutação dirigida, cobertura com limiar e gate visual com axe e baseline.
- ESP-15 Performance: PASSA. orçamento de performance medido no CI em `scripts/perf_budget.py`, núcleo abaixo de 50 ms e vitrine abaixo de 300 KB.
- ESP-16 Acessibilidade: PASSA. axe-core sem critical ou serious, contraste nos tokens, foco visível, movimento reduzido e cores forçadas do sistema na folha de estilo.
- ESP-17 Código limpo e higiene: PASSA. ruff e mypy verdes no CI, sem monolito de interface e sem travessão nos materiais, conferido por `scripts/quality.py`.
- ESP-18 Documentação e DX: PASSA. README com uso, THREAT-MODEL com catálogo A57 a A64, matriz A65, runbook e resposta a incidente nomeados.
- ESP-19 Release e supply chain: PASSA. SBOM CycloneDX no CI, actions fixadas por SHA com actions.lock e Socket na cadeia de suprimentos.
- ESP-20 Observabilidade e incidente: PASSA. uptime horário, security.txt publicado, issue de alerta e runbook com subida, saúde, diagnóstico, rollback e escalação.
- ESP-21 Dados, ML e IA Aplicada: PASSA. sem modelo nem inferência escondida: regra determinística com fonte e validade; IA Aplicada aqui é automação conferível, não caixa-preta.
