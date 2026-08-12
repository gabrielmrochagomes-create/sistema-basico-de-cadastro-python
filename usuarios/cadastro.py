class Dados:

    def __init__(self, nome, cpf, rg, email, senha):
        self.nome = nome
        self.cpf = cpf
        self.rg = rg
        self.email = email
        self.senha = senha


class Cadastro:

    def cadastro_nome(self):

        nome = input("Digite o nome do usuário: ")
        cpf = input("Digite o CPF do usuário: ")
        rg = input("Digite o RG do usuário: ")
        email = input("Digite o email do usuário: ")
        senha = input("Digite a senha do usuário: ")

        return Dados(nome, cpf, rg, email, senha)


    def cadastrar_nomes(self):

        nomes = []

        quantidade = int(
            input("Digite a quantidade de nomes que deseja cadastrar: ")
        )

        for i in range(quantidade):

            print(f"\n| Cadastro: {i + 1} |\n")

            usuario = self.cadastro_nome()

            nomes.append(usuario)

        return nomes


cadastro = Cadastro()

usuarios = cadastro.cadastrar_nomes()


print("\n| Usuários cadastrados |")

for usuario in usuarios:

    print(f"""
Nome: {usuario.nome}
CPF: {usuario.cpf}
RG: {usuario.rg}
Email: {usuario.email}
Senha: {usuario.senha}
""")
