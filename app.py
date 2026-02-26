from flask import Flask, redirect, render_template, request

from model.genero import recuperar_generos
from model.musica import recuperar_musicas, adicionar_musica, excluir_musica


app = Flask(__name__)


@app.route("/")
@app.route("/home", methods=["GET"])
def pagina_principal():
    #recuperando as musicas
    musicas = recuperar_musicas()
    #recuperando os generos
    generos = recuperar_generos()
    #mostrando a página
    return render_template("principal.html", musicas = musicas, generos = generos)


@app.route("/admin")
def pagina_admin():
    #recuperando as musicas
    musicas = recuperar_musicas()
    #recuperando os generos
    generos = recuperar_generos()
    #mostrando a página
    return render_template("administracao.html",
                           musicas = musicas,
                           generos = generos)

@app.route("/post/musica", methods=["POST"])
def inserir_musica():
    nome = request.form.get("nome")
    cantor = request.form.get("cantor")
    duracao = request.form.get("duracao")
    url_imagem = request.form.get("url_imagem")
    genero = request.form.get("genero") 
    if adicionar_musica(cantor,duracao, nome, url_imagem, genero):
        return redirect ("/admin") 
    else:
        return "ERRO AO ADICIONAR MÚSICA"


@app.route("/delete/musica/<codigo>", methods=["GET"])
def api_excluir_musica(codigo):
    excluir_musica(codigo)
    return redirect("/admin")


if __name__ == "__main__":
    app.run(debug=True)