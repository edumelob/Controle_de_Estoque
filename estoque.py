import json
import os

class StockManager:
    FILE_PATH = "data/stock.json"

    def __init__(self):
        self.stock = self.load_stock()

    def load_stock(self):
        """Carrega o estoque do arquivo JSON"""
        if not os.path.exists(self.FILE_PATH):
            return {}
        with open(self.FILE_PATH, "r") as f:
            return json.load(f)

    def save_stock(self):
        """Salva o estoque no arquivo JSON"""
        with open(self.FILE_PATH, "w") as f:
            json.dump(self.stock, f, indent=4)

    def add_product(self, name, quantity):
        """Adiciona um novo produto ao estoque"""
        if name in self.stock:
            print("⚠️ Produto já existe, use 'atualizar quantidade'.")
        else:
            self.stock[name] = quantity
            self.save_stock()
            print(f"✅ Produto '{name}' adicionado com {quantity} unidades.")

    def update_stock(self, name, quantity):
        """Atualiza a quantidade de um produto"""
        if name not in self.stock:
            print("❌ Produto não encontrado.")
        else:
            self.stock[name] += quantity
            self.save_stock()
            print(f"📦 Produto '{name}' atualizado. Nova quantidade: {self.stock[name]}")

    def remove_product(self, name):
        """Remove um produto do estoque"""
        if name in self.stock:
            del self.stock[name]
            self.save_stock()
            print(f"🗑️ Produto '{name}' removido do estoque.")
        else:
            print("❌ Produto não encontrado.")

    def show_stock(self):
        """Exibe o estoque completo"""
        if not self.stock:
            print("📭 Estoque vazio.")
        else:
            print("\n=== Estoque Atual ===")
            for produto, quantidade in self.stock.items():
                print(f"🧾 {produto}: {quantidade} unidades")

    @staticmethod
    def help():
        """Mostra instruções básicas do sistema"""
        print("""
📘 AJUDA - STOCKWATCHER
1️⃣ Adicione novos produtos
2️⃣ Atualize quantidades
3️⃣ Remova produtos antigos
4️⃣ Veja o estoque completo
        """)
