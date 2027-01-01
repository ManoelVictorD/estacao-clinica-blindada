"""QA visual: axe, regressao visual com baseline e estados da UI.

Capturas screenshot em desktop, tablet e mobile, roda axe-core real
(reprova violacao critical ou serious), compara a estrutura renderizada
com a baseline versionada em tests/visual-baselines/estrutura.json
(diff nomeado reprova) e exercita os estados carregando, vazio e erro
da ferramenta. Console precisa ficar silencioso em todas as larguras.
"""
import functools
import http.server
import json
import os
import pathlib
import sys
import threading

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "reports/qa-visual"
BASELINE = RAIZ / "tests/visual-baselines/estrutura.json"
LARGURAS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 390, 844)]


def caminho_axe() -> pathlib.Path:
    candidatos = [
        os.environ.get("AXE_PATH", ""),
        "/tmp/axe-tools/node_modules/axe-core/axe.min.js",
        str(RAIZ / "node_modules/axe-core/axe.min.js"),
    ]
    for candidato in candidatos:
        if candidato and pathlib.Path(candidato).exists():
            return pathlib.Path(candidato)
    raise AssertionError(
        "axe-core nao encontrado: instale axe-core no CI antes do QA visual")


def estrutura(pagina) -> dict:
    return pagina.evaluate(
        """() => ({
          titulo: document.title,
          h1: document.querySelector('h1')?.textContent.trim(),
          secoes: [...document.querySelectorAll('main section, main aside')]
            .map(e => e.querySelector('h2')?.textContent.trim()),
          controles: [...document.querySelectorAll('input[type=checkbox]')]
            .map(e => e.id),
          botao: document.getElementById('btn-calcular')?.textContent.trim(),
          resultado_inicial: document.querySelector('#resultado h3')
            ?.textContent.trim(),
        })""")


def conferir_estados(pagina) -> None:
    # Estado vazio: nenhum controle marcado mostra proxima acao.
    pagina.evaluate(
        "[...document.querySelectorAll('input[type=checkbox]')]"
        ".forEach(e => { e.checked = false; })")
    pagina.click("#btn-calcular")
    pagina.wait_for_selector(".vazio-estado", timeout=3000)
    texto_vazio = pagina.inner_text("#resultado")
    assert "Nenhum controle marcado" in texto_vazio, texto_vazio
    # Estado de erro: tempo negativo mostra erro com recuperacao.
    pagina.fill("#f-minutos", "-5")
    pagina.click("#btn-calcular")
    pagina.wait_for_selector(".erro", timeout=3000)
    texto_erro = pagina.inner_text("#resultado")
    assert "Corrija o valor" in texto_erro, texto_erro
    # Estado carregando: clique valido mostra carregando e depois resultado.
    pagina.fill("#f-minutos", "42")
    pagina.evaluate("document.getElementById('f-rede').checked = true")
    pagina.click("#btn-calcular")
    pagina.wait_for_selector(".carregando", timeout=3000)
    pagina.wait_for_selector("#resultado h3", timeout=3000)
    assert pagina.get_attribute("#resultado", "aria-busy") == "false"


def main() -> int:
    SAIDA.mkdir(parents=True, exist_ok=True)
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    axe_js = caminho_axe().read_text(encoding="utf-8")
    erros = []
    # Servidor local: o axe le a folha de estilo por XHR para contraste,
    # o que file:// bloqueia por CORS e polui o console.
    manipulador = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{servidor.server_address[1]}/index.html"
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in LARGURAS:
            contexto = navegador.new_context(
                viewport={"width": largura, "height": altura},
                bypass_csp=True)
            pagina = contexto.new_page()
            pagina.on("console", lambda m: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.goto(url)
            pagina.wait_for_timeout(400)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            assert not overflow, f"rolagem horizontal em {nome}"
            sem_rotulo = pagina.evaluate(
                "[...document.querySelectorAll('input,select,textarea')]"
                ".filter(e=>!e.closest('label')"
                "&&(!e.id||!document.querySelector(`label[for='${e.id}']`)))"
                ".length")
            assert sem_rotulo == 0, f"campo sem rótulo em {nome}: {sem_rotulo}"
            # Regressao visual: estrutura renderizada contra a baseline.
            atual = estrutura(pagina)
            diff = {k: (baseline.get(k), atual.get(k)) for k in baseline
                    if baseline.get(k) != atual.get(k)}
            assert not diff, f"diff visual contra baseline em {nome}: {diff}"
            # Axe real: critical ou serious reprova, sem regra desligada.
            pagina.add_script_tag(content=axe_js)
            violacoes = pagina.evaluate(
                "async () => { const r = await window.axe.run(document, "
                "{resultTypes: ['violations']}); return r.violations"
                ".filter(v => ['critical', 'serious'].includes(v.impact))"
                ".map(v => v.id + ':' + v.impact); }")
            assert not violacoes, f"axe critical/serious em {nome}: {violacoes}"
            pagina.screenshot(path=str(SAIDA / f"{nome}.png"), full_page=True)
            if nome == "desktop":
                conferir_estados(pagina)
            contexto.close()
        navegador.close()
    servidor.shutdown()
    assert not erros, f"console com erro: {erros}"
    print("qa visual ok: axe sem critical/serious, baseline visual sem diff, "
          "estados carregando/vazio/erro exercitados, 3 larguras, console limpo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
