from src.conexao_bq import criar_conexao
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from src.utils.formatacao_brl import formatar_moeda


# Caminho da consulta
PASTA_PROJETO = Path(__file__).resolve().parents[2]
CONSULTA = (PASTA_PROJETO/"consultas"/"buscar_resumo_vendas_diaria.sql")

def gerar_resumo_diario():
  consulta = CONSULTA.read_text(encoding="utf-8-sig")
  cliente = criar_conexao()
  job = cliente.query(consulta, location="US")
  resultado = job.result()
  resumo = next(iter(resultado), None)

  hoje = datetime.now(ZoneInfo("America/Sao_Paulo")).date()
  ontem = hoje - timedelta(days=1)

  if resumo is None:
    print("Nenhum resumo encontrado na tabela")
    return None
  if resumo["data"] != ontem:
    print(f"Resumo desatualizado.")
    return None
  
  blocos = [
    {
      "type": "layout",
      "block_id": "resumo_diario",
      "label": f"📊 Resumo Diário — {resumo['data']} 📊",
      "is_label_visible": True,
      "rows": [
          {
            "items": [
              {
                "block": {
                  "type": "section",
                  "text": {
                    "type": "mrkdwn",
                    "text": (
                      f"*💰 Valor Bruto*\n"
                      f"{formatar_moeda(resumo['valor_bruto'])}"
                    )
                  }
                },
                "width": "standard"
              },
              {
                "block": {
                  "type": "section",
                  "text": {
                    "type": "mrkdwn",
                    "text": (
                      f"*🎯 Ticket Médio*\n"
                      f"{formatar_moeda(resumo['ticket_medio'])}"
                    )
                  }
                },
                "width": "standard"
              }
            ]
          },
          {
            "items": [
              {
                "block": {
                  "type": "section",
                  "text": {
                    "type": "mrkdwn",
                    "text": (
                      f"*👥 Clientes*\n"
                      f"{resumo['qtd_clientes']}"
                    )
                  }
                },
                "width": "standard"
              },
              {
                "block": {
                  "type": "section",
                  "text": {
                    "type": "mrkdwn",
                    "text": (
                      f"*🛒 Pedidos*\n"
                      f"{resumo['qtd_pedidos']}"
                    )
                  }
                },
                "width": "standard"
              }
            ]
          },
          {
            "items": [
              {
                "block": {
                  "type": "section",
                  "text": {
                    "type": "mrkdwn",
                    "text": (
                      f"*📦 Unidades vendidas*\n"
                      f"{resumo['qtd_unidades_vendidas']}"
                    )
                  }
                },
                "width": "wide"
              }
            ]
          }
        ]
    }
  ]

  return blocos
