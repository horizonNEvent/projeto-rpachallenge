import pandas as pd
import json
from pathlib import Path
import sys

nome_arquivo = "challenge.xlsx"

def obter_caminho_planilha(nome: str):
    # retorna o caminho absoluto do arquivo dentro da pasta do projeto
    return Path(__file__).resolve().parent / nome

def extracao_planilha(planilha):
    planilha_path = Path(planilha)
    if not planilha_path.exists():
        raise FileNotFoundError(f"Planilha não encontrada: {planilha_path}")

    df = pd.read_excel(planilha_path)
    lista_dicionarios = df.to_dict(orient="records")

    output_path = planilha_path.parent / "clientes.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(lista_dicionarios, f, indent=4, ensure_ascii=False)

    return output_path

if __name__ == "__main__":
    try:
        caminho = obter_caminho_planilha(nome_arquivo)
        gerado = extracao_planilha(caminho)
        print(f"Arquivo gerado: {gerado}")
    except Exception as e:
        print(f"Erro: {e}")
        sys.exit(1)