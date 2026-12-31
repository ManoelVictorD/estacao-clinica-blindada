"""Inventário e ensaio de restauração da estação clínica (sem tocar no aparelho)."""
from __future__ import annotations

CONTROLES = {
    "rede_isolada": 25, "usb_bloqueado": 15, "contas_minimas": 15,
    "atualizacoes_em_dia": 15, "copia_fora_da_maquina": 20,
    "ensaio_restauracao": 10,
}


def avaliar(dados: dict) -> dict:
    """Pontua controles e estima o tempo de volta a partir do ensaio medido."""
    pontos = sum(p for nome, p in CONTROLES.items() if dados.get(nome))
    faltam = [n for n in CONTROLES if not dados.get(n)]
    try:
        minutos = float(dados.get("minutos_ensaio", 0))
    except (TypeError, ValueError):
        return {"ok": False, "erro": "Tempo do ensaio precisa ser número."}
    if minutos < 0:
        return {"ok": False, "erro": "Tempo do ensaio não pode ser negativo."}
    if pontos >= 90:
        veredito = "Estação pronta para provar isolamento e volta."
    elif pontos >= 60:
        veredito = "Base existe, mas a prova ainda falha nos itens faltantes."
    else:
        veredito = "Estação exposta: tratar antes do próximo incidente."
    return {"ok": True, "pontos": pontos, "faltam": faltam,
            "tempo_volta_min": minutos or None, "veredito": veredito,
            "aviso": "Backup sem ensaio é promessa, não restauração."}
