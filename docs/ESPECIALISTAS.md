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
