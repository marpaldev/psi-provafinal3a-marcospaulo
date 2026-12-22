"""Conferência manual. Não calcula nota nem inicia o Flask."""

from models import Livro, Usuario
from processamento import validar_livro


def mostrar(titulo, autor, esperado):
    print(f"\nEntrada: titulo={titulo!r}, autor={autor!r}")
    print("  Esperado:", esperado)
    try:
        print("  Obtido:  ", repr(validar_livro(titulo, autor)))
    except Exception as falha:
        print("  Falha:   ", type(falha).__name__, falha)


if __name__ == "__main__":
    print("R2 — atributos de relacionamento encontrados:")
    print("  Usuario.livros:", hasattr(Usuario, "livros"))
    print("  Livro.usuario: ", hasattr(Livro, "usuario"))

    print("\nR1 — compare os retornos. As mensagens podem ter outras palavras.")
    mostrar(
        "  Dom Casmurro  ",
        "  Machado de Assis  ",
        '({"titulo": "Dom Casmurro", "autor": "Machado de Assis"}, None)',
    )
    mostrar("   ", "Machado de Assis", "(None, aviso que contenha 'título')")
    mostrar("Dom Casmurro", "   ", "(None, aviso que contenha 'autor')")

    print("\nR3 e R4 — rode py app.py e teste no navegador.")
