# Modelo de ameaças: Estação Clínica Blindada

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-06-30 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. HIL físico: só onde o tipo pede, com roteiro e ressalva
no repositório. A vitrine publicada passa por DAST ZAP baseline e uptime
horário, mesmo sendo estática.

Tripwire de detecção (nunca acessar): https://canarytokens.com/about/y9tghbssif9mecqcrnvz3zd5b/index.html


## Catálogo de ameaças A57 a A64 e matriz A65 (correção de 01/01/2027)

Superfície conferida neste produto: vitrine estática no GitHub Pages,
núcleo Python local em `src/estacao_clinica.py`, desktop Tkinter em
`src/desktop.py` e workflows do GitHub Actions. A dor que ele resolve é
a estação do equipamento clínico sem prova de isolamento e sem ensaio
de restauração medido. Ameaça que não toca essa superfície entra como
N/A por superfície inexistente, nunca por improbabilidade.

| Item | Leitura neste repo | Prevenção e prova |
|---|---|---|
| A57 cobertura por catálogo | entrada hostil, segredo, dependência, CI, dado com fonte e frescor, interface | matriz viva neste arquivo e em `docs/TESTES.md`; lacuna nomeada reprova a entrega |
| A58 ASVS por risco | sem conta, sem sessão e sem dado pessoal persistido em servidor | validação de tipo e faixa no núcleo, erro legível sem eco de dado hostil, CSP fechada na vitrine |
| A59 LLM e agente | sem modelo, sem prompt e sem ferramenta de agente neste produto | N/A por superfície inexistente; texto vindo de fora é dado, nunca instrução executável |
| A60 KEV e inventário | dependências de teste e actions fixadas por SHA | Dependabot, pip-audit, Socket e alertas conferidos na auditoria recorrente |
| A61 SLSA e proveniência | SBOM CycloneDX gerado no CI a cada push | SBOM no CI e actions por SHA com actions.lock versionado |
| A62 superfícies | vitrine Pages, núcleo Python, desktop Tkinter e workflows | trilha própria por superfície nos testes, no gate visual e no contrato |
| A63 humano | cópia do repo, link falso e uso fora do recorte declarado | canário A49 plantado sem acesso, fonte e validade declaradas, recorte no README |
| A64 resposta exercitada | falha de Pages, dado vencido e regressão de regra | runbook de operação em `docs/RUNBOOK.md`, drill de rollback e frescor que reprova ao vencer |

Matriz de testes A65: unidade e fronteira no núcleo rodadas por
`python -m unittest discover -s tests`, fuzz de entrada hostil,
mutação dirigida dos vereditos, cobertura com limiar de 80 sobre
`src/`, lint e tipos, contrato de conteúdo e frescor, gate visual com
axe, console silencioso e regressão contra baseline quando há
interface, segredos em histórico, SAST, SBOM, DAST ZAP e drill de
rollback no CI. Camada sem superfície neste produto fica N/A nomeada
em `docs/TESTES.md`, com o motivo escrito, e nunca é pulada em
silêncio.
