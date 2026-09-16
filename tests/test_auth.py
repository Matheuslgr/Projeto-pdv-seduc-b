from app.auth import hash_senha, verificar_senha

#Rodar o teste: python -m pytest
#pip install pytest

def test_hash_senha_gera_string_diferente_original():
    senha = "Dani@0703"
    hash_gerado = hash_senha(senha)

    #Testar a função
    assert hash_gerado != senha


# Testar a funcao verificar_senha
def test_verificar_senha_aceita_senha_correta():
    senha = "santos@123"
    hash_gerado = hash_senha(senha)
    resultado =  verificar_senha(senha, hash_gerado)

    # Testar a função
    assert resultado == True


# Criar a funcao para verifivcar se senha rejeite uma senha errada!
def test_verificar_senha_rejeita_senha_errada():
    senha = "jaozadatopzera"
    senha_incorreta = "outrasenha"
    hash_gerado = hash_senha(senha)
    resultado = verificar_senha(senha_incorreta, hash_gerado)

    # Testar a função
    assert resultado == False