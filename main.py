"""

    O PROJETO RESUME-SE A UMA PLATAFORMA DE GERENCIAMENTO DE VÍDEOS,
    ESPELHANDO-SE PARCIALMENTE EM PLATAFORMAS COMO VIMEO E O NIVO.

#     MAS PARA O TP1 DO PROJETO DE BLOCO IREI APENAS CRIAR UM MOCK DE UMA LISTA
#     QUE IRÁ POSSUIR DADOS QUE PODERÃO POR SUA VEZ SEREM ADICIONADOS, MODIFICADOS,
#     DELETADOS, LISTADOS ETC...
#
# """
from datetime import datetime

from db.database import SessionLocal
from models.Video import Video

#
# # Mock inicial de vídeos
# videos = [
#     ["Vídeo 01", "Descrição do vídeo 01", "2025-08-23", ["1028", "720", "480", "360"]],
#     ["Vídeo 02", "Descrição do vídeo 02", "2025-08-22", ["1028", "720", "480", "360"]],
#     ["Vídeo 03", "Descrição do vídeo 03", "2025-08-21", ["1028", "720", "480", "360"]]
# ]
#
# """
#     get_all_videos é uma função que faz um print dos elementos da lista videos.
#
#     1. Desenvolver programas simples em Python
#     O aluno utilizou loops (for e/ou while) em sua implementação? SIM
# """
#
#
# def get_all_videos():
#     for i, video in enumerate(videos):
#         print(video)

def get_all_videos():
    session = SessionLocal()
    try:
        videos = session.query(Video).order_by(Video.id).all()
        if not videos:
            print("📭 Nenhum vídeo cadastrado.\n")
        else:
            print("\n🎬 Lista de vídeos cadastrados:")
            for v in videos:
                print(f"[{v.id}] {v.title} - {v.description or 'Sem descrição'} "
                      f"({v.date or 'Sem data'}) | Qualidade: {v.quality or 'N/D'}")
            print()
    finally:
        session.close()

# """
#     add_video é uma função que faz adiciona um elemento por vez a lista videos.
# """
#
def add_video():
    session = SessionLocal()
    try:
        title = input("Digite o título do vídeo: ")
        description = input("Digite a descrição: ")
        date_input = input("Digite a data (YYYY-MM-DD): ")
        quality = input("Digite a qualidade (ex: 1080p, 720p, etc): ")

        try:
            date = datetime.strptime(date_input, "%Y-%m-%d").date()
        except ValueError:
            print("⚠️ Data inválida! Usando data atual.")
            date = datetime.now().date()

        novo_video = Video(
            title=title,
            description=description,
            date=date,
            quality=quality
        )

        session.add(novo_video)
        session.commit()
        print(f"✅ Vídeo '{title}' adicionado com sucesso!\n")

    except Exception as e:
        session.rollback()
        print("❌ Erro ao adicionar vídeo:", e)
    finally:
        session.close()




# """
#     remove_video é uma função que remove um elemento da lista pelo indice do mesmo,
#      pretendo a posteriore modificar o método para que os elementos possam ser devidamente removidos
#       por id.
# """
#
#
def remove_video():
    session = SessionLocal()
    try:
        id_video = input("Digite o ID do vídeo a remover: ")
        video = session.query(Video).filter(Video.id == id_video).first()

        if video:
            session.delete(video)
            session.commit()
            print(f"🗑️ Vídeo '{video.title}' removido com sucesso!\n")
        else:
            print("❌ Nenhum vídeo encontrado com esse ID.\n")

    except Exception as e:
        session.rollback()
        print("❌ Erro ao remover vídeo:", e)
    finally:
        session.close()


# """
# Loop principal do sistema de gerenciamento de vídeos.
#
# Este loop apresenta um menu interativo que permite ao usuário gerenciar a lista de vídeos
# armazenados em memória (mock). O menu se repete indefinidamente até que o usuário escolha
# a opção de saída.
#
# Opções disponíveis:
#     1 - Listar vídeos
#         Executa get_all_videos() e mostra todos os vídeos com seus índices.
#
#     2 - Adicionar vídeo
#         Executa add_video() para incluir um novo vídeo na lista. O usuário deve informar
#         título, descrição e data.
#
#     3 - Remover vídeo
#         Solicita ao usuário o índice do vídeo e executa remove_video(id) para excluir
#         o vídeo correspondente.
#
#     4 - Sair
#         Encerra a execução do programa.
#
# Caso seja digitada uma opção inválida, o sistema exibirá uma mensagem de erro e retornará
# ao menu inicial.
# """
while True:
    print("=== MENU ===")
    print("1 - Listar vídeos")
    print("2 - Adicionar vídeo")
    print("3 - Remover vídeo")
    print("4 - Sair")

    opt = input("Escolha uma opção: ")

    match opt:
        case "1":
            get_all_videos()
            print()
        case "2":
            add_video()
            print()

        case "3":
            id = int(input("Entre o indice do elemento a ser removido: "))
            remove_video(id)
            print()

        case "4":
            print("Saindo do sistema...")
            break
        case _:
            print("❌ Opção inválida! Tente novamente.\n")

