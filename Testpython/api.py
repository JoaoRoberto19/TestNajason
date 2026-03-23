import requests
from config import SUPABASE_FUNCTION_URL, ACCESS_TOKEN


def enviar_stats(stats):
    # Validação básica
    if not SUPABASE_FUNCTION_URL or not ACCESS_TOKEN:
        raise ValueError("Configuração inválida: verifique SUPABASE_FUNCTION_URL e ACCESS_TOKEN")

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "stats": stats
    }

    try:
        response = requests.post(SUPABASE_FUNCTION_URL, json=payload, headers=headers)

        print("\n=== RESPOSTA DA API ===")
        print("Status:", response.status_code)

        resposta = response.json()
        print(resposta)

        # Mostrar score (importante pra prova)
        if "score" in resposta:
            print("\n SCORE:", resposta["score"])
            print(" Feedback:", resposta.get("feedback", ""))

        return resposta

    except requests.exceptions.RequestException as e:
        print("\n ERRO AO ENVIAR PARA API")
        print(e)
        return None