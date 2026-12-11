from pathlib import Path
import requests

PASTA_PROJETO = Path(__file__).resolve().parent.parent
WEBHOOK = PASTA_PROJETO/"chave"/"slack_webhook.txt"

def enviar_mensagem(blocos):
  if not blocos:
    print("Mensagem vazia. Nenhum envio realizado.")
  slack_webhook_url = WEBHOOK.read_text(encoding="utf-8").strip()
  payload = {"blocks": blocos}
  resposta = requests.post(
    slack_webhook_url,
    json=payload,
    timeout=15
  )
  resposta.raise_for_status()

  if resposta.text == "ok":
    print("Mensagem enviada com sucesso ao Slack.")
  else:
    print(f"Erro de envio: {resposta.text}")