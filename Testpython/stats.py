def calcular_stats(resultados):
    stats = {
        "total_municipios": 0,
        "total_ok": 0,
        "total_nao_encontrado": 0,
        "total_erro_api": 0,
        "pop_total_ok": 0,
        "medias_por_regiao": {}
    }

    soma_regiao = {}
    count_regiao = {}

    for r in resultados:
        stats["total_municipios"] += 1

        status = r["status"]
        pop = int(r["populacao_input"])

        if status == "OK":
            stats["total_ok"] += 1
            stats["pop_total_ok"] += pop

            regiao = r["regiao"]

            if regiao:
                soma_regiao[regiao] = soma_regiao.get(regiao, 0) + pop
                count_regiao[regiao] = count_regiao.get(regiao, 0) + 1

        elif status == "NAO_ENCONTRADO":
            stats["total_nao_encontrado"] += 1

        elif status == "ERRO_API":
            stats["total_erro_api"] += 1

    # calcular médias
    for regiao in soma_regiao:
        stats["medias_por_regiao"][regiao] = (
            soma_regiao[regiao] / count_regiao[regiao]
        )

    return stats