from pathlib import Path
from google.cloud import bigquery
from google.oauth2 import service_account

BASE_DIR = Path(__file__).resolve().parent.parent

CAMINHO_CHAVE = BASE_DIR / "chave" / "minha-loja-513715-93a43a5c2f78.json"
PROJETO_ID = "minha-loja-513715"

def criar_conexao():
  credenciais = service_account.Credentials.from_service_account_file(CAMINHO_CHAVE)
  cliente_bq = bigquery.Client(project=PROJETO_ID, credentials=credenciais)
  return cliente_bq