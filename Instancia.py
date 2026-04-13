class Instancia:
    def importar_instancia(self, instances):
        with open(instances, 'r') as arquivo:
            linhas = arquivo.readlines()
            for linha in linhas[6:]:
                cidade = linha.strip().split('\n')
                self.cidades.append((cidade[0], int(cidade[1]), int(cidade[2])))
    
    def __init__(self, nome, comment, type, dimension, edge_weight_type, cidades, limite):
        self.nome = nome
        self.comment = comment
        self.type = type
        self.dimension = dimension
        self.edge_weight_type = edge_weight_type
        self.cidades = cidades
        self.limite = limite

    # A função __str__ deve apenas retornar a string de como você quer que o objeto seja lido
    def __str__(self):
        return f"Instancia: {self.nome}, Type: {self.type}, Dimension: {self.dimension}, Edge_weight_type: {self.edge_weight_type}, Cidades: {len(self.cidades)}, Limite: {self.limite}"

Instancia1 = Instancia.importar_instancia('instances/att48.tsp')

Instancia = Instancia1

print(Instancia1)