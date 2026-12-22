from flask import Flask, redirect, url_for
from sqlalchemy import select
from werkzeug.security import generate_password_hash

from acervo import acervo_bp
from auth import auth_bp
from database import Base, Sessao, engine
from models import Usuario


app = Flask(__name__)
app.config["SECRET_KEY"] = "chave-de-desenvolvimento-minha-estante"

app.register_blueprint(auth_bp)
app.register_blueprint(acervo_bp)


def preparar_banco():
    Base.metadata.create_all(engine)
    with Sessao() as sessao:
        existe = sessao.scalars(
            select(Usuario).where(Usuario.email == "lia@escola.edu.br")
        ).first()
        if existe is None:
            sessao.add(
                Usuario(
                    nome="Lia",
                    email="lia@escola.edu.br",
                    senha_hash=generate_password_hash("estante123"),
                )
            )
            sessao.commit()


preparar_banco()


@app.route("/")
def inicio():
    return redirect(url_for("acervo.estante"))


if __name__ == "__main__":
    app.run(debug=True)
