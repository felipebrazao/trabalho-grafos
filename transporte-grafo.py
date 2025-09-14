from collections import defaultdict

class SistemaTransporte:
    def __init__(self):
        self.matriz_adjacencia = []
        self.cidades = []
        self.cidade_para_indice = {}
        self.num_cidades = 0

    def adicionar_cidade(self, cidade):
        if cidade not in self.cidade_para_indice:
            self.cidades.append(cidade)
            self.cidade_para_indice[cidade] = self.num_cidades
            self.num_cidades += 1
            
            for linha in self.matriz_adjacencia:
                linha.append(float('inf'))
            
            nova_linha = [float('inf')] * self.num_cidades
            nova_linha[self.num_cidades - 1] = 0
            self.matriz_adjacencia.append(nova_linha)
            
            print(f"🏙️ Cidade '{cidade}' adicionada!")

    def adicionar_rota(self, origem, destino, distancia, bidirecional=True):
        if origem in self.cidade_para_indice and destino in self.cidade_para_indice:
            i = self.cidade_para_indice[origem]
            j = self.cidade_para_indice[destino]
            
            self.matriz_adjacencia[i][j] = distancia
            
            if bidirecional:
                self.matriz_adjacencia[j][i] = distancia
                print(f"🛣️ Rota bidirecional {origem} ↔ {destino}: {distancia}km")
            else:
                print(f"➡️ Rota direcional {origem} → {destino}: {distancia}km")
        else:
            print("❌ Uma ou ambas cidades não existem!")

    def floyd_warshall(self):
        n = self.num_cidades
        if n == 0:
            return [], []
        
        dist = [[self.matriz_adjacencia[i][j] for j in range(n)] for i in range(n)]
        proximo = [[j if self.matriz_adjacencia[i][j] != float('inf') else None 
                   for j in range(n)] for i in range(n)]
        
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        proximo[i][j] = proximo[i][k]
        
        return dist, proximo

    def encontrar_caminho(self, origem, destino):
        if origem not in self.cidade_para_indice or destino not in self.cidade_para_indice:
            return None, float('inf')
        
        dist, proximo = self.floyd_warshall()
        i = self.cidade_para_indice[origem]
        j = self.cidade_para_indice[destino]
        
        if dist[i][j] == float('inf'):
            return None, float('inf')
        
        caminho = []
        atual = i
        while atual is not None:
            caminho.append(self.cidades[atual])
            if atual == j:
                break
            atual = proximo[atual][j]
        
        return caminho, dist[i][j]

    def verificar_conexidade(self):
        dist, _ = self.floyd_warshall()
        
        conexo = True
        componentes_desconectadas = []
        
        for i in range(self.num_cidades):
            for j in range(self.num_cidades):
                if i != j and dist[i][j] == float('inf'):
                    conexo = False
                    componentes_desconectadas.append(
                        (self.cidades[i], self.cidades[j])
                    )
        
        return conexo, componentes_desconectadas

    def encontrar_circuitos(self):
        circuitos = []
        
        def dfs_circuito(atual, origem, caminho, visitados):
            if len(caminho) > 1 and atual == origem:
                circuitos.append(caminho[:])
                return
            
            if len(caminho) > self.num_cidades:
                return
            
            i = self.cidade_para_indice[atual]
            for j in range(self.num_cidades):
                proxima_cidade = self.cidades[j]
                
                if (self.matriz_adjacencia[i][j] != float('inf') and 
                    self.matriz_adjacencia[i][j] != 0):
                    
                    if proxima_cidade == origem and len(caminho) >= 3:
                        circuitos.append(caminho + [proxima_cidade])
                    elif proxima_cidade not in visitados:
                        visitados.add(proxima_cidade)
                        dfs_circuito(proxima_cidade, origem, 
                                   caminho + [proxima_cidade], visitados)
                        visitados.remove(proxima_cidade)
        
        for cidade in self.cidades:
            visitados = {cidade}
            dfs_circuito(cidade, cidade, [cidade], visitados)
        
        circuitos_unicos = []
        for circuito in circuitos:
            if len(circuito) >= 4:
                circuito_normalizado = tuple(sorted(circuito[:-1])) + (circuito[-1],)
                if circuito_normalizado not in [tuple(sorted(c[:-1])) + (c[-1],) 
                                               for c in circuitos_unicos]:
                    circuitos_unicos.append(circuito)
        
        return circuitos_unicos[:5]

    def mostrar_matriz_adjacencia(self):
        print("📊 MATRIZ DE ADJACÊNCIA:")
        print("     ", end="")
        for cidade in self.cidades:
            print(f"{cidade[:8]:>8}", end=" ")
        print()
        
        for i, cidade_origem in enumerate(self.cidades):
            print(f"{cidade_origem[:8]:>8}", end=" ")
            for j in range(self.num_cidades):
                valor = self.matriz_adjacencia[i][j]
                if valor == float('inf'):
                    print("     ∞  ", end=" ")
                else:
                    print(f"{valor:>7.0f} ", end=" ")
            print()

    def estatisticas_completas(self):
        print("📈 ESTATÍSTICAS DO SISTEMA:")
        print(f"🏙️ Total de cidades: {self.num_cidades}")
        
        total_rotas = 0
        for i in range(self.num_cidades):
            for j in range(self.num_cidades):
                if i != j and self.matriz_adjacencia[i][j] != float('inf'):
                    total_rotas += 1
        
        print(f"🛣️ Total de rotas: {total_rotas}")
        
        conexo, desconectadas = self.verificar_conexidade()
        print(f"🔗 Grafo conexo: {'Sim' if conexo else 'Não'}")
        
        if not conexo:
            print(f"❌ Pares desconectados: {len(desconectadas)}")

def main():
    print("🚗 SISTEMA DE TRANSPORTE - CONCEITOS DE GRAFOS")
    print("=" * 60)

    sistema = SistemaTransporte()

    cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Brasília", "Salvador"]
    for cidade in cidades:
        sistema.adicionar_cidade(cidade)

    print("\n" + "=" * 60)

    print("📍 ADICIONANDO ROTAS:")
    rotas = [
        ("São Paulo", "Rio de Janeiro", 430, True),
        ("São Paulo", "Belo Horizonte", 580, True),
        ("São Paulo", "Brasília", 1150, False),
        ("Rio de Janeiro", "Belo Horizonte", 440, True),
        ("Belo Horizonte", "Brasília", 740, True),
        ("Brasília", "Salvador", 1450, True),
        ("Rio de Janeiro", "Salvador", 1200, False),
    ]

    for origem, destino, dist, bidirecional in rotas:
        sistema.adicionar_rota(origem, destino, dist, bidirecional)

    print("\n" + "=" * 60)

    print("🔍 DEMONSTRAÇÃO DOS CONCEITOS:")

    print("\n1️⃣ ESTRUTURA DE DADOS - MATRIZ DE ADJACÊNCIA:")
    sistema.mostrar_matriz_adjacencia()

    print("\n2️⃣ ALGORITMO FLOYD-WARSHALL - MENOR CAMINHO:")
    caminho, distancia = sistema.encontrar_caminho("São Paulo", "Salvador")
    if caminho:
        print(f"🎯 Menor rota SP → Salvador: {' → '.join(caminho)}")
        print(f"📏 Distância total: {distancia}km")

    print("\n3️⃣ CONCEITO DE CONEXIDADE:")
    conexo, desconectadas = sistema.verificar_conexidade()
    print(f"🔗 O grafo é conexo: {'Sim' if conexo else 'Não'}")
    if desconectadas:
        print(f"❌ Exemplos de pares desconectados: {desconectadas[:3]}")

    print("\n4️⃣ CONCEITO DE CIRCUITOS:")
    circuitos = sistema.encontrar_circuitos()
    if circuitos:
        print("🔄 Circuitos encontrados:")
        for i, circuito in enumerate(circuitos[:3], 1):
            print(f"   Circuito {i}: {' → '.join(circuito)}")
    else:
        print("❌ Nenhum circuito encontrado")

    print("\n5️⃣ ESTATÍSTICAS:")
    sistema.estatisticas_completas()

if __name__ == "__main__":
    main()