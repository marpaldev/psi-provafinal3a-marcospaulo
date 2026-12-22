def validar_livro(titulo_texto, autor_texto):
    """Recebe dois textos. Devolve (dados, None) ou (None, mensagem)."""
    # TODO R1: substitua o pass pela validação descrita no enunciado.
    dados = {}
    try:
        titulo = titulo_texto.strip()
        autor = autor_texto.strip()
        try:
            dados["titulo"] = str(titulo)
            dados["autor"] = str(autor)
        except Exception:
            dados = None

        if dados is None:
            raise ValueError("Esperado valores tipo texto nestes campos.")
        if titulo == "" and autor == "":
            raise ValueError("Os campos não podem estar vazios.")
        if titulo == "":
            raise ValueError("Informe o título.")
        if autor == "":
            raise ValueError("Informe o autor.")

    except ValueError as e:
        mensagem = str(e)
        return None, mensagem

    return dados, None
