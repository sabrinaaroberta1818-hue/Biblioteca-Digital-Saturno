
def cadastrar_livro(cliente, titulo="O Pequeno Príncipe", **dados):
    formulario = {
        "titulo": titulo,
        "autor": dados.get("autor", "Antoine de Saint-Exupéry"),
        "ano": dados.get("ano", "1943"),
        "descricao": dados.get("descricao", "Livro de teste"),
    }
    return cliente.post("/api/livros", data=formulario)


def test_pagina_inicial_responde(cliente):
    resposta = cliente.get("/")
    assert resposta.status_code == 200
    assert b"Saturno" in resposta.data


def test_catalogo_lista_livros(cliente):
    resposta = cliente.get("/api/livros")
    assert resposta.status_code == 200
    assert resposta.get_json() == []


def test_consulta_categorias(cliente):
    resposta = cliente.get("/api/categorias")
    assert resposta.status_code == 200
    assert resposta.get_json() == []


def test_cadastro_de_livro(cliente):
    resposta = cadastrar_livro(cliente)
    assert resposta.status_code == 201
    assert resposta.get_json()["id"]

    catalogo = cliente.get("/api/livros").get_json()
    assert len(catalogo) == 1
    assert catalogo[0]["titulo"] == "O Pequeno Príncipe"


def test_nao_cadastra_livro_sem_titulo(cliente):
    resposta = cliente.post("/api/livros", data={"titulo": "   "})
    assert resposta.status_code == 400
    assert resposta.get_json()["erro"] == "O título é obrigatório."


def test_edicao_de_livro(cliente):
    cadastro = cadastrar_livro(cliente)
    id_livro = cadastro.get_json()["id"]

    resposta = cliente.put(
        f"/api/livros/{id_livro}",
        data={
            "titulo": "O Pequeno Príncipe - edição atualizada",
            "autor": "Antoine de Saint-Exupéry",
            "ano": "1943",
            "descricao": "Descrição alterada",
        },
    )

    assert resposta.status_code == 200
    livros = cliente.get("/api/livros").get_json()
    assert livros[0]["titulo"] == "O Pequeno Príncipe - edição atualizada"
    assert livros[0]["descricao"] == "Descrição alterada"


def test_exclusao_de_livro(cliente):
    cadastro = cadastrar_livro(cliente)
    id_livro = cadastro.get_json()["id"]

    resposta = cliente.delete(f"/api/livros/{id_livro}")

    assert resposta.status_code == 200
    assert cliente.get("/api/livros").get_json() == []


def test_edicao_de_livro_inexistente(cliente):
    resposta = cliente.put(
        "/api/livros/id-inexistente",
        data={"titulo": "Livro"},
    )
    assert resposta.status_code == 404