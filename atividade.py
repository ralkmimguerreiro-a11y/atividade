class Aluno:
    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso

    def mostrar_dados(self):
        print("Nome:", self.nome)
        print("Idade:", self.idade)
        print("Curso:", self.curso)
        print("-------------------")

    def mudar_curso(self, novo_curso):
        self.curso = novo_curso


aluno1 = Aluno("Carlos", 20, "Informática")
aluno2 = Aluno("Mariana", 19, "Administração")

aluno1.mostrar_dados()
aluno2.mostrar_dados()

aluno1.mudar_curso("Engenharia de Software")

print("Após mudança de curso:")
aluno1.mostrar_dados()