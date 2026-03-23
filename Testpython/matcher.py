import unicodedata
from difflib import get_close_matches



def normalizar(texto):
    texto = texto.lower()
    texto = unicodedata.normalize('NFKD', texto).encode('ASCII', 'ignore').decode('ASCII')
    return texto



def encontrar_municipio(nome_input, municipios):
    nome_norm = normalizar(nome_input)

  
    for m in municipios:
        if normalizar(m["nome"]) == nome_norm:
            return m

   
    nomes_ibge = [normalizar(m["nome"]) for m in municipios]

    matches = get_close_matches(nome_norm, nomes_ibge, n=1, cutoff=0.8)

    if matches:
        nome_match = matches[0]

        for m in municipios:
            if normalizar(m["nome"]) == nome_match:
                return m

    
    return None