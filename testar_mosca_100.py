from mosca_seguranca import MoscaSeguranca
ok = 0
for i in range(50):  # normal: mosca invisivel
    if MoscaSeguranca().vigiar(f"programa{i}", "emitir evento normal") is None: ok += 1
for acao in ["adulterar eventos", "apagar eventos", "forjar evento",
             "golpe por telefone", "invasao sem permissao"] * 10:
    if MoscaSeguranca().vigiar("estranho", acao) == "BLOQUEIO IMEDIATO": ok += 1
print(f"{ok}/100"); assert ok == 100
