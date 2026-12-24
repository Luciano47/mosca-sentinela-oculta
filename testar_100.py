from mosca_sentinela_oculta import Sentinela
ok=0
for i in range(100):
 s=Sentinela()
 if i%5==0: ok+=s.ip("1.1.1.1",grave=True)["tipo"]=="bloqueio"
 elif i%5==1:
  for _ in range(5): r=s.senha("u",False)
  ok+=r["tipo"]=="bloqueio"
 elif i%5==2: ok+=s.ligacao("999",repetiu=3)["tipo"]=="bloqueio"
 elif i%5==3: ok+=s.mensagem("x","pix urgente clique aqui")["tipo"]=="bloqueio"
 else: ok+=s.mensagem("amigo","oi, tudo bem?")["tipo"]=="observado" and s.ativa
print(f"{ok}/100")
