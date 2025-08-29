arquivo = "municipios-br.txt"

with open(arquivo, "r", encoding="utf-8") as f:
    municipios = [linha.strip() for linha in f if linha.strip()]

saida = 'palavras = [ ' + ', '.join(f'"{m}"' for m in municipios) + ' ]'

print(saida)
