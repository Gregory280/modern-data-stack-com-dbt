
from src.relatorios.resumo_semanal import gerar_resumo_semanal
from src.slack import enviar_mensagem

def main():
    blocos = gerar_resumo_semanal()

    if blocos:
        enviar_mensagem(blocos)

if __name__ == "__main__":
    main()
