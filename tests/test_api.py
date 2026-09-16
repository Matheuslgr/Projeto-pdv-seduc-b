from app.models.produto import Produto
from app.models.categoria import Categoria


def test_listar_produtos_retorna_200(cliente):
    response = cliente.get("/produtos")
    assert response.status_code == 200
