import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_FUNCTION_URL = os.getenv("SUPABASE_FUNCTION_URL")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")


IBGE_BASE_URL = "https://servicodados.ibge.gov.br/api/v1"


INPUT_FILE = "input.csv"
OUTPUT_FILE = "resultado.csv"