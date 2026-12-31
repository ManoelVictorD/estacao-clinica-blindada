"use strict";

function calcular(v){
  const pesos={rede:25,usb:15,contas:15,atualizacoes:15,copia:20,ensaio:10};
  const nomes={rede:"rede isolada",usb:"USB bloqueado",contas:"contas mínimas",
    atualizacoes:"atualizações",copia:"cópia fora da máquina",ensaio:"ensaio de restauração"};
  let pontos=0; const faltam=[];
  for(const k in pesos){ if(v[k]) pontos+=pesos[k]; else faltam.push(nomes[k]); }
  const veredito=pontos>=90?"Estação pronta para provar isolamento e volta."
    :pontos>=60?"Base existe, mas a prova falha nos itens faltantes."
    :"Estação exposta: tratar antes do próximo incidente.";
  return {titulo:pontos+" de 100 pontos",selo:veredito,
    linhas:[faltam.length?"Falta: "+faltam.join(", ")+".":"Nenhum controle faltando.",
    (+v.minutos>0)?"Tempo de volta medido: "+v.minutos+" min."
      :"Sem ensaio medido: tempo de volta é desconhecido, não zero.",
    "Backup sem ensaio é promessa, não restauração."]};
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.replaceChildren();
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}
document.getElementById("btn-calcular").addEventListener("click", () => {
  mostrar(calcular({
    rede: document.getElementById("f-rede").type === "checkbox" ? document.getElementById("f-rede").checked : document.getElementById("f-rede").value,
    usb: document.getElementById("f-usb").type === "checkbox" ? document.getElementById("f-usb").checked : document.getElementById("f-usb").value,
    contas: document.getElementById("f-contas").type === "checkbox" ? document.getElementById("f-contas").checked : document.getElementById("f-contas").value,
    atualizacoes: document.getElementById("f-atualizacoes").type === "checkbox" ? document.getElementById("f-atualizacoes").checked : document.getElementById("f-atualizacoes").value,
    copia: document.getElementById("f-copia").type === "checkbox" ? document.getElementById("f-copia").checked : document.getElementById("f-copia").value,
    ensaio: document.getElementById("f-ensaio").type === "checkbox" ? document.getElementById("f-ensaio").checked : document.getElementById("f-ensaio").value,
    minutos: document.getElementById("f-minutos").type === "checkbox" ? document.getElementById("f-minutos").checked : document.getElementById("f-minutos").value
  }));
});
mostrar(calcular({
    rede: document.getElementById("f-rede").type === "checkbox" ? document.getElementById("f-rede").checked : document.getElementById("f-rede").value,
    usb: document.getElementById("f-usb").type === "checkbox" ? document.getElementById("f-usb").checked : document.getElementById("f-usb").value,
    contas: document.getElementById("f-contas").type === "checkbox" ? document.getElementById("f-contas").checked : document.getElementById("f-contas").value,
    atualizacoes: document.getElementById("f-atualizacoes").type === "checkbox" ? document.getElementById("f-atualizacoes").checked : document.getElementById("f-atualizacoes").value,
    copia: document.getElementById("f-copia").type === "checkbox" ? document.getElementById("f-copia").checked : document.getElementById("f-copia").value,
    ensaio: document.getElementById("f-ensaio").type === "checkbox" ? document.getElementById("f-ensaio").checked : document.getElementById("f-ensaio").value,
    minutos: document.getElementById("f-minutos").type === "checkbox" ? document.getElementById("f-minutos").checked : document.getElementById("f-minutos").value
}));
