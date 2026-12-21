from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(title="Carinha de Anjo - Homologacao", docs_url=None, redoc_url=None, openapi_url=None)
PRECOS = {"bercario1": (720,920), "bercario2": (680,890), "maternal": (680,890), "contraturno": (640,None)}
NOMES = {"bercario1":"Berçário I", "bercario2":"Berçário II", "maternal":"Maternal", "contraturno":"Contraturno escolar"}
class Plano(BaseModel):
    turma: str
    periodo: str
    modalidade: str = "regular"
    frequencia: int | None = None

@app.get("/health")
def health():
    return {"status":"ok", "ambiente":"demonstracao"}

@app.post("/simular")
def simular(p: Plano):
    from fastapi import HTTPException
    if p.turma not in PRECOS or p.periodo not in ("manha","tarde","integral"):
        raise HTTPException(422, "Turma ou periodo invalido")
    if p.turma == "contraturno" and p.periodo == "integral":
        raise HTTPException(422, "Integral indisponivel para contraturno")
    integral = p.periodo == "integral"
    if p.modalidade == "regular":
        valor = PRECOS[p.turma][int(integral)]
    elif p.modalidade == "alternados" and p.turma != "contraturno" and p.frequencia in (2,3):
        valor = {(2,False):460,(2,True):580,(3,False):520,(3,True):650}[(p.frequencia,integral)]
    elif p.modalidade == "avulsa" and p.turma != "contraturno":
        valor = 100 if integral else 70
    else:
        raise HTTPException(422, "Combinacao nao habilitada na demonstracao")
    return {"turma":NOMES[p.turma], "periodo":p.periodo, "modalidade":p.modalidade, "valor_reais":valor, "demonstracao":True}

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML

HTML = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Carinha de Anjo • Testes 2027</title><style>body{font-family:system-ui;background:#f8f8fc;color:#17233e;margin:0;padding:24px}main{max-width:580px;margin:25px auto;background:white;padding:28px;border-radius:20px;box-shadow:0 8px 25px #18274415}h1{color:#233b74}label{display:block;margin-top:16px;font-weight:600}select,button{width:100%;padding:12px;border-radius:9px;margin-top:7px;font-size:1rem}select{border:1px solid #aab}button{background:#233b74;color:white;border:0;margin-top:25px;cursor:pointer}#resultado{font-size:1.25rem;margin-top:22px}small{color:#555}</style></head><body><main><h1>Carinha de Anjo 💙</h1><p>Simulador de valores • 2027</p><p><strong>Somente demonstração, sem cadastro ou armazenamento.</strong></p><label>Turma<select id="turma"><option value="bercario1">Berçário I</option><option value="bercario2">Berçário II</option><option value="maternal">Maternal</option><option value="contraturno">Contraturno escolar</option></select></label><label>Modalidade<select id="modalidade"><option value="regular">Mensalidade regular</option><option value="alternados">Dias alternados</option><option value="avulsa">Diária avulsa</option></select></label><label id="freqLabel">Frequência<select id="frequencia"><option value="2">2 vezes por semana</option><option value="3">3 vezes por semana</option></select></label><label>Período<select id="periodo"><option value="manha">Manhã • 7h às 12h</option><option value="tarde">Tarde • 13h às 18h</option><option value="integral">Integral • 7h às 18h20</option></select></label><button id="calcular">Calcular valor</button><div id="resultado" aria-live="polite"></div><p><small>Mensalidades antecipadas: pagou, usou. Aviso interno previsto: 5 dias antes. Não use dados pessoais reais.</small></p></main><script>const $=id=>document.getElementById(id);function ajustar(){let c=$('turma').value==='contraturno';$('periodo').querySelector('option[value="integral"]').disabled=c;if(c&&$('periodo').value==='integral')$('periodo').value='manha';$('modalidade').querySelector('option[value="alternados"]').disabled=c;$('modalidade').querySelector('option[value="avulsa"]').disabled=c;if(c)$('modalidade').value='regular';$('freqLabel').style.display=$('modalidade').value==='alternados'?'block':'none';$('resultado').textContent=''}$('turma').onchange=ajustar;$('modalidade').onchange=ajustar;$('calcular').onclick=async()=>{try{let r=await fetch('/simular',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({turma:$('turma').value,periodo:$('periodo').value,modalidade:$('modalidade').value,frequencia:Number($('frequencia').value)})});let d=await r.json();$('resultado').textContent=r.ok?'Valor: R$ '+d.valor_reais.toFixed(2).replace('.',','):(d.detail||'Erro de simulação')}catch(e){$('resultado').textContent='Não foi possível consultar o servidor.'}};ajustar()</script></body></html>"""
