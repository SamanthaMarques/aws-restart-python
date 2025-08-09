# Perfil aleatório

from faker import Faker

fake = Faker("pt_BR")

def gerar_usuario():
    nome = fake.name()
    email = fake.email()
    cpf = fake.cpf()
    pais = fake.current_country()

    user = f"""
    nome: {nome}
    email: {email}
    cpf: {cpf}
    país: {pais}
    """
    return user

usuario = gerar_usuario()
print(usuario)