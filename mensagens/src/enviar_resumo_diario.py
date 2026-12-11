from src.relatorios.resumo_diario import gerar_resumo_diario
from src.slack import enviar_mensagem

def main():
    blocos = gerar_resumo_diario()

    if blocos:
        enviar_mensagem(blocos)

if __name__ == "__main__":
    main()