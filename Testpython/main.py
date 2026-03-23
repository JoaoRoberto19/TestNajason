import csv

from ibge import carregar_municipios_ibge
from matcher import encontrar_municipio
from stats import calcular_stats
from api import enviar_stats
from config import INPUT_FILE, OUTPUT_FILE


def main():
    print("Carregando municípios do IBGE.")
    municipios_ibge = carregar_municipios_ibge()

    if not municipios_ibge:
        print("Não foi possível carregar dados do IBGE")
        return

    resultados = []

    print("Processando arquivo de entrada.")

    with open(INPUT_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            nome = row["municipio"]
            pop = row["populacao"]

            try:
                municipio = encontrar_municipio(nome, municipios_ibge)

                if municipio:
                    uf = municipio["microrregiao"]["mesorregiao"]["UF"]["sigla"]
                    regiao = municipio["microrregiao"]["mesorregiao"]["UF"]["regiao"]["nome"]

                    resultados.append({
                        "municipio_input": nome,
                        "populacao_input": pop,
                        "municipio_ibge": municipio["nome"],
                        "uf": uf,
                        "regiao": regiao,
                        "id_ibge": municipio["id"],
                        "status": "OK"
                    })

                else:
                    resultados.append({
                        "municipio_input": nome,
                        "populacao_input": pop,
                        "municipio_ibge": "",
                        "uf": "",
                        "regiao": "",
                        "id_ibge": "",
                        "status": "NAO_ENCONTRADO"
                    })

            except Exception as e:
                print(f" Erro ao processar '{nome}': {e}")

                resultados.append({
                    "municipio_input": nome,
                    "populacao_input": pop,
                    "municipio_ibge": "",
                    "uf": "",
                    "regiao": "",
                    "id_ibge": "",
                    "status": "ERRO_API"
                })

  

    with open(OUTPUT_FILE, "w", newline='', encoding='utf-8') as f:
        campos = [
            "municipio_input",
            "populacao_input",
            "municipio_ibge",
            "uf",
            "regiao",
            "id_ibge",
            "status"
        ]

        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(resultados)

  

    stats = calcular_stats(resultados)

    

    enviar_stats(stats)

    print("\n Processo finalizado com sucesso!")


if __name__ == "__main__":
    main()