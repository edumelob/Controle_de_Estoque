from stock_manager import StockManager

manager = StockManager()

def menu():
    print("\n=== StockWatcher ===")
    print("1. Adicionar produto")
    print("2. Atualizar quantidade")
    print("3. Remover produto")
    print("4. Ver estoque")
    print("5. Ajuda")
    print("6. Sair")

while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do produto: ")
        qtd = int(input("Quantidade inicial: "))
        manager.add_product(nome, qtd)

    elif opcao == "2":
        nome = input("Nome do produto: ")
        qtd = int(input("Quantidade para adicionar/remover (use negativo): "))
        manager.update_stock(nome, qtd)

    elif opcao == "3":
        nome = input("Nome do produto a remover: ")
        manager.remove_product(nome)

    elif opcao == "4":
        manager.show_stock()

    elif opcao == "5":
        StockManager.help()

    elif opcao == "6":
        print("👋 Encerrando o sistema de estoque. Até mais!")
        break

    else:
        print("❌ Opção inválida, tente novamente.")
