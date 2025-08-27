import requests
import json
import csv


def coletar_cidades_todos_estados():
    # Lista de siglas de todos os estados do Brasil
    estados = [
        "AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", 
        "MT", "MS", "MG", "PA", "PB", "PR", "PE", "PI", "RJ", "RN", 
        "RS", "RO", "RR", "SC", "SP", "SE", "TO"
    ]

    for uf in estados:
        url = f"https://servicodados.ibge.gov.br/api/v1/localidades/estados/{uf}/municipios"
        response = requests.get(url)

        if response.status_code != 200:
            print(f"⚠️ Erro ao buscar dados do IBGE para {uf}: {response.status_code}")
            continue

        cidades = response.json()

        # Extrai apenas nome e id
        cidades_lista = [{"id": c["id"], "nome": c["nome"]} for c in cidades]

        # Salva em JSON
        with open(f"cidades_{uf}.json", "w", encoding="utf-8") as f:
            json.dump(cidades_lista, f, ensure_ascii=False, indent=2)

        # Salva em CSV
        with open(f"cidades_{uf}.csv", "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "nome"])
            writer.writeheader()
            writer.writerows(cidades_lista)

        # Salva em TXT (apenas nomes)
        with open(f"cidades_{uf}.txt", "w", encoding="utf-8") as f:
            for cidade in cidades_lista:
                f.write(cidade["nome"] + "\n")

        print(f"✅ Arquivos salvos para {uf}: cidades_{uf}.json, cidades_{uf}.csv, cidades_{uf}.txt")


if __name__ == "__main__":
    coletar_cidades_todos_estados()
