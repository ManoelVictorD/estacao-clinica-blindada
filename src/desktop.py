"""Aplicativo desktop local (Tkinter) da estação clínica blindada."""
from __future__ import annotations

from estacao_clinica import CONTROLES, avaliar

ROTULOS = {
    "rede_isolada": "Rede clínica isolada e provada",
    "usb_bloqueado": "USB bloqueado na estação",
    "contas_minimas": "Contas mínimas, sem administrador diário",
    "atualizacoes_em_dia": "Atualizações em dia",
    "copia_fora_da_maquina": "Cópia fora da máquina",
    "ensaio_restauracao": "Ensaio de restauração feito",
}


def main() -> None:
    import tkinter as tk

    janela = tk.Tk()
    janela.title("Estação Clínica Blindada")
    variaveis = {}
    for nome in CONTROLES:
        var = tk.BooleanVar()
        variaveis[nome] = var
        tk.Checkbutton(janela, text=ROTULOS[nome], variable=var).pack(anchor="w")
    saida = tk.Label(janela, text="", wraplength=420, justify="left")

    def conferir() -> None:
        dados = {n: v.get() for n, v in variaveis.items()}
        r = avaliar(dados)
        saida.config(text=f"{r['pontos']} de 100. {r['veredito']}")

    tk.Button(janela, text="Conferir estação", command=conferir).pack(pady=8)
    saida.pack(padx=12, pady=8)
    janela.mainloop()


if __name__ == "__main__":
    main()
