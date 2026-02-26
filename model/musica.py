from database.conexao import conectar


def recuperar_musicas():
    #passo 1 e 2 já feito
    conexao, cursor = conectar()

    #executando a consulta
    cursor.execute("SELECT codigo, cantor, duracao, nome, url_imagem, nome_genero,ativo FROM musica;")

    #recuperando os dados
    musicas = cursor.fetchall()

    #fechar a conexão
    conexao.close()

    return musicas


def adicionar_musica(cantor, duracao, nome, url_imagem, nome_genero):
    conexao, cursor = conectar()

    cursor.execute("""
                   INSERT INTO musica (cantor, duracao, nome, url_imagem, nome_genero)
                        VALUES
                   (%s, %s, %s, %s, %s);
                   """,
                   [cantor, duracao,nome, url_imagem, nome_genero]
                   )
    

def excluir_musica(codigo):
    conexao, cursor = conectar()

    #Executar exclusao
    cursor.execute(
        """
           DELETE FROM musica WHERE codigo = %s;
        """ ,
        [codigo]
    )


    #recuperando os dados
    conexao.commit()

    #fechar a conexão
    conexao.close()