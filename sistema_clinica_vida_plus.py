# sistema_clinica_vida_plus.py
# Sistema de Gestão para Clínica Vida+
# Compatível com VS Code

class SistemaClinica:
    def __init__(self):
        self.pacientes = []
    
    def cadastrar_paciente(self):
        """Cadastra um novo paciente no sistema"""
        print("\n=== CADASTRO DE PACIENTE ===")
        try:
            nome = input("Nome do paciente: ").strip()
            if not nome:
                print("Erro: Nome não pode estar vazio.")
                return
            
            idade = int(input("Idade: "))
            if idade < 0 or idade > 150:
                print("Erro: Idade deve estar entre 0 e 150 anos.")
                return
            
            telefone = input("Telefone: ").strip()
            if not telefone:
                print("Erro: Telefone não pode estar vazio.")
                return
            
            paciente = {
                "nome": nome,
                "idade": idade,
                "telefone": telefone
            }
            
            self.pacientes.append(paciente)
            print("✅ Paciente cadastrado com sucesso!")
            
        except ValueError:
            print("❌ Erro: Idade deve ser um número inteiro.")
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")
    
    def ver_estatisticas(self):
        """Exibe estatísticas dos pacientes cadastrados"""
        if not self.pacientes:
            print("\n📊 Nenhum paciente cadastrado ainda.")
            return
        
        print("\n=== ESTATÍSTICAS DOS PACIENTES ===")
        total_pacientes = len(self.pacientes)
        soma_idades = sum(paciente["idade"] for paciente in self.pacientes)
        idade_media = soma_idades / total_pacientes
        
        paciente_mais_novo = min(self.pacientes, key=lambda x: x["idade"])
        paciente_mais_velho = max(self.pacientes, key=lambda x: x["idade"])
        
        print(f"👥 Total de pacientes cadastrados: {total_pacientes}")
        print(f"📈 Idade média dos pacientes: {idade_media:.1f} anos")
        print(f"👶 Paciente mais novo: {paciente_mais_novo['nome']} ({paciente_mais_novo['idade']} anos)")
        print(f"👴 Paciente mais velho: {paciente_mais_velho['nome']} ({paciente_mais_velho['idade']} anos)")
    
    def buscar_paciente(self):
        """Busca pacientes pelo nome"""
        if not self.pacientes:
            print("\n🔍 Nenhum paciente cadastrado ainda.")
            return
        
        print("\n=== BUSCAR PACIENTE ===")
        nome_busca = input("Digite o nome do paciente: ").strip().lower()
        
        encontrados = []
        for paciente in self.pacientes:
            if nome_busca in paciente["nome"].lower():
                encontrados.append(paciente)
        
        if not encontrados:
            print("❌ Nenhum paciente encontrado com esse nome.")
        else:
            print(f"\n✅ {len(encontrados)} paciente(s) encontrado(s):")
            for i, paciente in enumerate(encontrados, 1):
                print(f"{i}. 📝 Nome: {paciente['nome']} | 🎂 Idade: {paciente['idade']} | 📞 Telefone: {paciente['telefone']}")
    
    def listar_pacientes(self):
        """Lista todos os pacientes cadastrados"""
        if not self.pacientes:
            print("\n📋 Nenhum paciente cadastrado ainda.")
            return
        
        print("\n=== TODOS OS PACIENTES CADASTRADOS ===")
        for i, paciente in enumerate(self.pacientes, 1):
            print(f"{i}. 📝 Nome: {paciente['nome']} | 🎂 Idade: {paciente['idade']} | 📞 Telefone: {paciente['telefone']}")
    
    def executar(self):
        """Executa o sistema principal"""
        print("🏥 === SISTEMA CLÍNICA VIDA+ === 🏥")
        
        while True:
            print("\n📋 Menu Principal:")
            print("1. 📝 Cadastrar paciente")
            print("2. 📊 Ver estatísticas")
            print("3. 🔍 Buscar paciente")
            print("4. 📋 Listar todos os pacientes")
            print("5. 🎯 Questões Teóricas")
            print("6. 🚶‍♂️ Simular Fila de Atendimento")
            print("7. ❌ Sair")
            
            try:
                opcao = input("👉 Escolha uma opção: ").strip()
                
                if opcao == "1":
                    self.cadastrar_paciente()
                elif opcao == "2":
                    self.ver_estatisticas()
                elif opcao == "3":
                    self.buscar_paciente()
                elif opcao == "4":
                    self.listar_pacientes()
                elif opcao == "5":
                    self.respostas_questoes_teoricas()
                elif opcao == "6":
                    self.algoritmo_fila_atendimento()
                elif opcao == "7":
                    print("\n👋 Obrigado por usar o Sistema Clínica Vida+! Até logo! 👋")
                    break
                else:
                    print("❌ Opção inválida. Por favor, escolha uma opção de 1 a 7.")
                    
            except KeyboardInterrupt:
                print("\n\n⚠️ Programa interrompido pelo usuário.")
                break
            except Exception as e:
                print(f"❌ Erro inesperado: {e}")

    def respostas_questoes_teoricas(self):
        """Explica as questões teóricas sobre lógica de atendimento"""
        print("\n" + "="*60)
        print("🧠 RESPOSTAS PARA AS QUESTÕES TEÓRICAS")
        print("="*60)
        
        print("\n1. 🎯 EXPRESSÕES LÓGICAS:")
        print("   Consulta Normal: (A ∧ B ∧ C) ∨ (B ∧ C ∧ D)")
        print("   Emergência: C ∧ (B ∨ D)")
        
        print("\n2. 📊 TABELA VERDADE CONSULTA NORMAL:")
        print("   A  B  C  D | Resultado")
        print("   " + "-" * 20)
        situacoes_consulta = 0
        for a in [False, True]:
            for b in [False, True]:
                for c in [False, True]:
                    for d in [False, True]:
                        resultado = (a and b and c) or (b and c and d)
                        if resultado:
                            situacoes_consulta += 1
                        print(f"   {int(a)}  {int(b)}  {int(c)}  {int(d)} | {int(resultado)}")
        
        print("\n3. 📊 TABELA VERDADE EMERGÊNCIA:")
        print("   A  B  C  D | Resultado")
        print("   " + "-" * 20)
        situacoes_emergencia = 0
        for a in [False, True]:
            for b in [False, True]:
                for c in [False, True]:
                    for d in [False, True]:
                        resultado = c and (b or d)
                        if resultado:
                            situacoes_emergencia += 1
                        print(f"   {int(a)}  {int(b)}  {int(c)}  {int(d)} | {int(resultado)}")
        
        print("\n4. 📈 ANÁLISE:")
        print(f"   Consulta Normal: {situacoes_consulta} situações diferentes")
        print(f"   Emergência: {situacoes_emergencia} situações diferentes")
        
        print("\n5. 🏥 SITUAÇÃO PRÁTICA:")
        print("   Condições: A=F, B=V, C=V, D=F")
        consulta_normal = (False and True and True) or (True and True and False)
        emergencia = True and (True or False)
        print(f"   Consulta Normal: {'✅ SIM' if consulta_normal else '❌ NÃO'}")
        print(f"   Emergência: {'✅ SIM' if emergencia else '❌ NÃO'}")

    def algoritmo_fila_atendimento(self):
        """Simula o sistema de fila de atendimento"""
        print("\n" + "="*60)
        print("🚶‍♂️ ALGORITMO FILA DE ATENDIMENTO")
        print("="*60)
        
        print("\n📝 PSEUDOCÓDIGO:")
        print("   1. INICIAR fila_vazia")
        print("   2. PARA i DE 1 ATÉ 3 FAÇA:")
        print("      2.1 LER nome_paciente")
        print("      2.2 LER cpf_paciente")
        print("      2.3 ADICIONAR (nome_paciente, cpf_paciente) À FILA")
        print("   3. REMOVER primeiro_paciente DA FILA")
        print("   4. ATENDER primeiro_paciente")
        print("   5. MOSTRAR pacientes_restantes_na_fila")
        
        print("\n🖥️ IMPLEMENTAÇÃO EM PYTHON:")
        
        # Implementação da fila
        fila = []
        
        # Inserir 3 pacientes na fila
        print("\n📥 Inserindo 3 pacientes na fila:")
        for i in range(3):
            nome = input(f"   Nome do paciente {i+1}: ")
            cpf = input(f"   CPF do paciente {i+1}: ")
            fila.append({"nome": nome, "cpf": cpf})
            print(f"   ✅ Paciente {nome} adicionado à fila.")
        
        # Remover o primeiro paciente para atendimento
        if fila:
            primeiro_paciente = fila.pop(0)
            print(f"\n🎯 Atendendo: {primeiro_paciente['nome']} (CPF: {primeiro_paciente['cpf']})")
        
        # Mostrar quem ainda está na fila
        print("\n📋 Pacientes restantes na fila:")
        if fila:
            for i, paciente in enumerate(fila, 1):
                print(f"   {i}. {paciente['nome']} (CPF: {paciente['cpf']})")
        else:
            print("   ⚠️ Nenhum paciente na fila.")

def mostrar_diagrama_casos_uso():
    """Mostra a descrição do diagrama de casos de uso"""
    print("\n" + "="*60)
    print("📊 DIAGRAMA DE CASOS DE USO - CLÍNICA VIDA+")
    print("="*60)
    
    print("\n🎭 ATORES:")
    print("   • Secretária")
    print("   • Médico")
    print("   • Paciente")
    
    print("\n🎯 CASOS DE USO PRINCIPAIS:")
    
    print("\n   👩‍💼 SECRETÁRIA:")
    print("     • Cadastrar Paciente")
    print("     • Agendar Consulta")
    print("     • Confirmar Consulta")
    print("     • Cancelar Consulta")
    
    print("\n   👨‍⚕️ MÉDICO:")
    print("     • Cancelar Consulta")
    print("     • Gerar Receita")
    
    print("\n   💻 SISTEMA:")
    print("     • Imprimir Receita")
    
    print("\n   🔗 RELACIONAMENTOS:")
    print("     • Agendar Consulta <<include>> Cadastrar Paciente")
    print("     • Confirmar Consulta <<include>> Cadastrar Paciente")
    print("     • Gerar Receita <<include>> Imprimir Receita")
    
    print("\n   📝 REGRAS DE NEGÓCIO:")
    print("     • Para agendar/confirmar consulta: paciente deve estar cadastrado")
    print("     • Médico pode cancelar consultas e gerar receitas")
    print("     • Receitas são impressas automaticamente")

def main():
    """Função principal do programa"""
    print("🚀 Iniciando Sistema Clínica Vida+...")
    
    # Criar e executar o sistema
    sistema = SistemaClinica()
    sistema.executar()
    
    # Mostrar diagrama de casos de uso ao final
    mostrar_diagrama_casos_uso()

# Executar o programa
if __name__ == "__main__":
    main()