import csv

# --- CAMADA DE MODELO (ORIENTAÇÃO A OBJETOS) ---

class Imovel:
    """Classe base que define o comportamento geral de um imóvel."""
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor_base = 0.0

    def calcular_aluguel(self):
        """Método que será sobrescrito pelas subclasses (Polimorfismo)."""
        return self.valor_base

class Apartamento(Imovel):
    """Regras específicas para Apartamentos[cite: 17, 24, 26, 28]."""
    def __init__(self, quartos=1, tem_garagem=False, tem_criancas=True):
        super().__init__("Apartamento")
        self.valor_base = 700.00  # Valor padrão [cite: 17]
        self.quartos = quartos
        self.tem_garagem = tem_garagem
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        valor = self.valor_base
        # Adicional de R$ 200 para 2 quartos [cite: 24]
        if self.quartos == 2:
            valor += 200.00
        # Adicional de R$ 300 para vaga de garagem [cite: 26]
        if self.tem_garagem:
            valor += 300.00
        # Desconto de 5% se não houver crianças 
        if not self.tem_criancas:
            valor *= 0.95
        return valor

class Casa(Imovel):
    """Regras específicas para Casas[cite: 18, 25, 26]."""
    def __init__(self, quartos=1, tem_garagem=False):
        super().__init__("Casa")
        self.valor_base = 900.00  # Valor padrão [cite: 18]
        self.quartos = quartos
        self.tem_garagem = tem_garagem

    def calcular_aluguel(self):
        valor = self.valor_base
        # Adicional de R$ 250 para 2 quartos [cite: 25]
        if self.quartos == 2:
            valor += 250.00
        # Adicional de R$ 300 para vaga de garagem [cite: 26]
        if self.tem_garagem:
            valor += 300.00
        return valor

class Estudio(Imovel):
    """Regras específicas para Estúdios[cite: 19, 27]."""
    def __init__(self, num_vagas=0):
        super().__init__("Estúdio")
        self.valor_base = 1200.00  # Valor padrão [cite: 19]
        self.num_vagas = num_vagas

    def calcular_aluguel(self):
        valor = self.valor_base
        # Lógica de vagas para Estúdio 
        if self.num_vagas >= 2:
            # R$ 250 pelas primeiras 2 vagas + R$ 60 por cada vaga extra
            valor += 250.00 + (max(0, self.num_vagas - 2) * 60.00)
        elif self.num_vagas == 1:
            # Caso o usuário escolha apenas 1 vaga (ajuste de lógica comum)
            valor += 125.00 
        return valor

class Orcamento:
    """Classe responsável por gerenciar o contrato e exportar o CSV[cite: 20, 29, 30]."""
    def __init__(self, imovel, parcelas_contrato):
        self.imovel = imovel
        self.valor_contrato = 2000.00  # Valor fixo 
        # Garante que o parcelamento seja de 1 a 5 vezes 
        self.parcelas_contrato = max(1, min(parcelas_contrato, 5))

    def exibir_resumo(self):
        aluguel = self.imovel.calcular_aluguel()
        print(f"\n--- Resumo do Orçamento: {self.imovel.tipo} ---")
        print(f"Valor do Aluguel Mensal: R$ {aluguel:.2f}")
        print(f"Taxa de Contrato: R$ {self.valor_contrato:.2f} (em {self.parcelas_contrato}x)")
        print("-" * 40)

    def gerar_csv(self):
        aluguel = self.imovel.calcular_aluguel()
        valor_parc_contrato = self.valor_contrato / self.parcelas_contrato
        nome_arquivo = "orcamento_imobiliaria_rm.csv"

        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Mês', 'Aluguel (R$)', 'Contrato (R$)', 'Total (R$)'])
            
            # Gera as 12 parcelas do orçamento 
            for mes in range(1, 13):
                p_contrato = valor_parc_contrato if mes <= self.parcelas_contrato else 0.0
                total_mensal = aluguel + p_contrato
                writer.writerow([mes, f"{aluguel:.2f}", f"{p_contrato:.2f}", f"{total_mensal:.2f}"])
        
        print(f"Arquivo CSV '{nome_arquivo}' gerado com sucesso!")

# --- INTERFACE SIMPLES (MENU) ---

def main():
    print("SISTEMA DE ORÇAMENTO - IMOBILIÁRIA R.M")
    print("1. Apartamento\n2. Casa\n3. Estúdio")
    opcao = input("Escolha o tipo de imóvel: ")

    if opcao == '1':
        qnt_quartos = int(input("Quantidade de quartos (1 ou 2): "))
        garagem = input("Incluir vaga de garagem (s/n)? ").lower() == 's'
        criancas = input("Possui crianças (s/n)? ").lower() == 's'
        imovel = Apartamento(qnt_quartos, garagem, criancas)
    elif opcao == '2':
        qnt_quartos = int(input("Quantidade de quartos (1 ou 2): "))
        garagem = input("Incluir vaga de garagem (s/n)? ").lower() == 's'
        imovel = Casa(qnt_quartos, garagem)
    elif opcao == '3':
        vagas = int(input("Quantas vagas de estacionamento deseja? "))
        imovel = Estudio(vagas)
    else:
        print("Opção inválida.")
        return

    parcelas = int(input("Em quantas vezes deseja pagar o contrato (1 a 5)? "))
    orcamento = Orcamento(imovel, parcelas)
    
    orcamento.exibir_resumo()
    orcamento.gerar_csv()

if __name__ == "__main__":
    main()