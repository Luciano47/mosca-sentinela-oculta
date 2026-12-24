"""Mosca Sentinela Oculta: fica rodando escondida, sem interface, só atua quando identifica IP suspeito, tentativa de senha, ligação ou mensagem suspeita. Bloqueia, registra e emite pro SIEM. Não espiona conversa alheia: só sinais que o dono registra."""
import hashlib,time
from mosca_seguranca import MoscaSeguranca
class Sentinela:
 def __init__(s):
  s.mosca=MoscaSeguranca(); s.bloqueados=set(); s.falhas={}; s.eventos=[]; s.ativa=True
 def _hash(s,v): return hashlib.sha256(str(v).encode()).hexdigest()[:16]
 def _emit(s,tipo,alvo,sev,msg):
  e={"programa":"mosca-sentinela-oculta","tipo":tipo,"alvo_hash":s._hash(alvo),"severidade":sev,"mensagem":msg,"hora":int(time.time())}; s.eventos.append(e); return e
 def ip(s,ip,grave=False):
  if ip in s.bloqueados: return s._emit("bloqueio",ip,95,"IP bloqueado tentando de novo")
  if grave: s.bloqueados.add(ip); return s._emit("bloqueio",ip,100,"IP grave bloqueado pela sentinela")
  return s._emit("observado",ip,20,"IP observado, sem ação")
 def senha(s,usuario,acertou):
  if acertou: s.falhas[usuario]=0; return s._emit("login",usuario,10,"Senha correta")
  s.falhas[usuario]=s.falhas.get(usuario,0)+1
  if s.falhas[usuario]>=5: s.bloqueados.add(usuario); return s._emit("bloqueio",usuario,100,"5 senhas erradas: bloqueado")
  return s._emit("alerta",usuario,60,f"Senha errada {s.falhas[usuario]}x")
 def ligacao(s,numero,conhecido=False,repetiu=1):
  if numero in s.bloqueados: return s._emit("bloqueio",numero,90,"Ligação de número bloqueado")
  if not conhecido and repetiu>=3: s.bloqueados.add(numero); return s._emit("bloqueio",numero,85,"Ligação desconhecida repetida: bloqueada")
  return s._emit("observado",numero,30,"Ligação observada")
 def mensagem(s,remetente,texto):
  t=texto.lower(); golpe=any(p in t for p in ["pix urgente","codigo de verificacao","código de verificação","sua conta sera bloqueada","clique aqui","senha"])
  if golpe: s.bloqueados.add(remetente); return s._emit("bloqueio",remetente,95,"Mensagem com sinal de golpe: remetente bloqueado")
  return s._emit("observado",remetente,10,"Mensagem normal")
if __name__=="__main__":
 s=Sentinela(); print(s.ip("1.2.3.4",grave=True)); print(s.mensagem("desconhecido","pix urgente, clique aqui"))
