import datetime
from contato import Contato
from contato_emergencia import ContatoEmergencia
from evento import Evento
from agenda import Agenda

def ler_data(mensagem: str) -> datetime.date:
    while True:
        try:
            data_str = input(mensagem)
            return datetime.datetime.strptime(data_str, "%d/%m/%Y").date()
        except ValueError:
            print("❌ Formato inválido! Por favor, use o formato DD/MM/AAAA.")

def exibir_menu():
    print("\n" + "="*30)
    print("      SISTEMA DE AGENDA")
    print("="*30)
    print("1. Criar, editar e listar contatos")
    print("2. Criar contatos de emergência")
    print("3. Criar e listar eventos")
    print("4. Sair")
    print("="*30)

def gerenciar_contatos():
    print("\n--- Submenu Contatos ---")
    print("A. Criar Contato Comum")
    print("B. Editar Contato Existente")
    print("C. Listar Contatos")
    opcao = input("Escolha uma opção: ").upper()

    match opcao:
        case "A":
            nome = input("Nome: ")
            tel = input("Telefone: ")
            nasc = ler_data("Data de Nascimento (DD/MM/AAAA): ")
            email = input("E-mail: ")
            novo_contato = Contato(nome, tel, nasc, email)
            Agenda.adicionar(novo_contato)
            print("✅ Contato cadastrado com sucesso!")
            
        case "B":
            contatos = Agenda.contatos()
            if not contatos:
                print("⚠ Nenhum contato cadastrado para editar.")
                return
            
            for i, c in enumerate(contatos):
                print(f"[{i}] {c.nome}")
                
            try:
                idx = int(input("Escolha o número do contato que deseja editar: "))
                if 0 <= idx < len(contatos):
                    contato = contatos[idx]
                    print("Deixe em branco para manter o valor atual.")
                    
                    novo_nome = input(f"Novo Nome ({contato.nome}): ")
                    if novo_nome: contato.nome = novo_nome
                    
                    novo_tel = input(f"Novo Telefone ({contato.telefone}): ")
                    if novo_tel: contato.telefone = novo_tel
                    
                    alterar_data = input("Deseja alterar a data de nascimento? (s/n): ").lower()
                    if alterar_data == 's':
                        contato.datanasc = ler_data("Nova Data (DD/MM/AAAA): ")
                        
                    novo_email = input(f"Novo E-mail ({contato.e_mail}): ")
                    if novo_email: contato.e_mail = novo_email
                    
                    print("✅ Contato atualizado com sucesso!")
                else:
                    print("❌ Índice inválido.")
            except ValueError:
                print("❌ Entrada inválida.")
                
        case "C":
            contatos = Agenda.contatos()
            if not contatos:
                print("⚠ Nenhum contato cadastrado.")
            else:
                print("\n--- Lista de Contatos ---")
                for c in contatos:
                    print(c)
                    print("-" * 20)
        case _:
            print("❌ Opção inválida.")

def cadastrar_emergencia():
    print("\n--- Novo Contato de Emergência ---")
    nome = input("Nome: ")
    tel = input("Telefone: ")
    nasc = ler_data("Data de Nascimento (DD/MM/AAAA): ")
    email = input("E-mail: ")
    prio_str = input("Prioridade Alta? (S/N, Padrão 'S'): ").upper()
    prioridade = False if prio_str == 'N' else True
    
    novo_contato_emergencia = ContatoEmergencia(nome, tel, nasc, email, prioridade)
    Agenda.adicionar(novo_contato_emergencia)
    print("✅ Contato de emergência cadastrado com sucesso!")

def gerenciar_eventos():
    print("\n--- Submenu Eventos ---")
    print("A. Criar Evento")
    print("B. Listar Eventos")
    opcao = input("Escolha uma opção: ").upper()

    match opcao:
        case "A":
            contatos = Agenda.contatos()
            if not contatos:
                print("❌ Não é possível criar um evento sem contatos cadastrados. Crie um contato primeiro.")
                return
            
            desc = input("Descrição do Evento: ")
            inicio = ler_data("Data de Início (DD/MM/AAAA): ")
            fim = ler_data("Data de Término (DD/MM/AAAA): ")
            
            print("Selecione o contato associado:")
            for i, c in enumerate(contatos):
                print(f"[{i}] {c.nome}")
                
            try:
                idx = int(input("Número do contato: "))
                if 0 <= idx < len(contatos):
                    novo_evento = Evento(desc, inicio, fim, contatos[idx])
                    Agenda.adicionar(novo_evento)
                    print("✅ Evento criado com sucesso!")
                else:
                    print("❌ Índice inválido.")
            except ValueError:
                print("❌ Entrada inválida.")
                
        case "B":
            eventos = Agenda.eventos()
            if not eventos:
                print("⚠ Nenhum evento cadastrado.")
            else:
                print("\n--- Lista de Eventos ---")
                for e in eventos:
                    print(e.get_informacoes())
                    print("-" * 20)
        case _:
            print("❌ Opção inválida.")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-4): ")
        
        match opcao:
            case "1":
                gerenciar_contatos()
            case "2":
                cadastrar_emergencia()
            case "3":
                gerenciar_eventos()
            case "4":
                # Ao sair, exibe o total de eventos criados usando o método estático pedido
                print(f"\nFinalizando o sistema... Total de eventos criados: {Evento.get_total_eventos()}")
                print("Obrigado por usar a Agenda!")
                break
            case _:
                print("❌ Opção inválida! Escolha um número de 1 a 4.")

if __name__ == "__main__":
    main()