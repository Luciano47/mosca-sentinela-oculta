# Mosca Sentinela Oculta 🪰👁️

Fica rodando escondida, sem interface, só atua quando identifica: **IP suspeito, tentativa de senha, ligação ou mensagem suspeita**. Bloqueia, registra com hash (sem guardar número/senha em claro) e emite evento pro Mosca SIEM.

- IP grave → bloqueado na hora
- 5 senhas erradas → bloqueado
- Ligação desconhecida repetida 3x → bloqueada
- Mensagem com sinal de golpe (pix urgente, código, clique aqui) → remetente bloqueado

Limite honesto: só atua nos sinais que o dono registra no programa dele; não espiona conversa alheia nem entra em telefone de ninguém.

```
python3 mosca_sentinela_oculta.py
python3 testar_100.py
python3 testar_mosca_100.py
```

Teste 100/100 + Mosca 100/100. Licença MIT.

## Aberto para estudantes e universidades
Bem-vindos: fork, teste, issue e estudo.
