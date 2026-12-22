from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import select

from auth import login_obrigatorio
from database import Sessao
from models import Livro
from processamento import validar_livro


acervo_bp = Blueprint("acervo", __name__)


def livros_do_usuario(usuario_id):
    """Devolve os livros do usuário, em ordem alfabética de título."""
    with Sessao() as sessao:
        return sessao.scalars(
            select(Livro)
            .where(Livro.usuario_id == usuario_id)
            .order_by(Livro.titulo)
        ).all()


@acervo_bp.route("/estante", methods=["GET", "POST"])
# TODO R4: adicione @login_obrigatorio como decorador desta função.
@login_obrigatorio
def estante():
    if request.method == "POST":
        titulo = request.form.get("titulo", "")
        autor = request.form.get("autor", "")
        # TODO R3: substitua o aviso provisório pela integração descrita no enunciado.
        # Use validar_livro, render_template em caso de erro e Livro + add/commit
        # + redirect(url_for("acervo.estante")) em caso de sucesso.
        dado, falha = validar_livro(titulo, autor)
        if falha is not None:
            return render_template("estante.html", livros=livros_do_usuario(session["usuario_id"]), erro=falha)

        livro = Livro(titulo=dado["titulo"], autor=dado["autor"], usuario_id=session["usuario_id"])
        with Sessao() as sessao:
            sessao.add(livro)
            sessao.commit()
        
        return redirect(url_for("acervo.estante"))

    livros = livros_do_usuario(session.get("usuario_id"))
    return render_template("estante.html", livros=livros)
