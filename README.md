#  Processamento de Municípios com API do IBGE

Este projeto tem como objetivo processar um arquivo CSV contendo municípios brasileiros e suas populações, enriquecendo os dados com informações oficiais da API do IBGE, além de gerar estatísticas e enviar os resultados para uma API de correção.

---

##  Funcionalidades

- Leitura de arquivo `input.csv`
- Consumo da API pública de localidades do IBGE
- Matching de municípios (tratando acentos, caixa e erros de digitação)
- Geração de `resultado.csv` com dados enriquecidos
- Cálculo de estatísticas agregadas
- Envio dos resultados para uma API (Supabase Edge Function)
- Tratamento de erros



