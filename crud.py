import sqlite3
import os

# --- CONFIGURAÇÃO DO BANCO DE DADOS ---
def conectar():
    return sqlite3.connect('posto_saude.db')

def inicializar_banco():
    """Cria a tabela se ela não existir (Requisito: Armazenamento organizado)"""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medicamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            lote TEXT,
            validade TEXT,
            quantidade INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# --- FUNCIONALIDADES DO CRUD ---

# 1. CREATE (Adicionar)
def adicionar_medicamento():
    print("\n--- NOVO MEDICAMENTO ---")
    nome = input("Nome do medicamento: ")
    lote = input("Lote: ")
    validade = input("Validade (DD/MM/AAAA): ")
    try:
        qtd = int(input("Quantidade inicial: "))
        
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO medicamentos (nome, lote, validade, quantidade)
            VALUES (?, ?, ?, ?)
        """, (nome, lote, validade, qtd))
        conn.commit()
        conn.close()
        print(f"✅ Sucesso! '{nome}' adicionado ao estoque.")
    except ValueError:
        print("❌ Erro: A quantidade deve ser um número inteiro.")

# 2. READ (Ler/Consultar)
def consultar_estoque():
    print("\n--- ESTOQUE ATUAL ---")
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM medicamentos")
    dados = cursor.fetchall()
    conn.close()

    if not dados:
        print("O estoque está vazio.")
    else:
        print(f"{'ID':<5} {'NOME':<20} {'LOTE':<10} {'VALIDADE':<12} {'QTD'}")
        print("-" * 60)
        for med in dados:
            # med[0]=id, med[1]=nome, med[2]=lote, med[3]=validade, med[4]=qtd
            print(f"{med[0]:<5} {med[1]:<20} {med[2]:<10} {med[3]:<12} {med[4]}")

# 3. UPDATE (Atualizar)
def atualizar_medicamento():
    consultar_estoque() # Mostra a lista para a pessoa ver o ID
    try:
        id_med = int(input("\nDigite o ID do medicamento para atualizar: "))
        nova_qtd = int(input("Nova quantidade: "))
        
        conn = conectar()
        cursor = conn.cursor()
        # Verifica se o ID existe
        cursor.execute("SELECT * FROM medicamentos WHERE id = ?", (id_med,))
        if not cursor.fetchone():
            print("❌ ID não encontrado.")
        else:
            cursor.execute("UPDATE medicamentos SET quantidade = ? WHERE id = ?", (nova_qtd, id_med))
            conn.commit()
            print(f"✅ Quantidade do ID {id_med} atualizada para {nova_qtd}.")
        conn.close()
    except ValueError:
        print("❌ Erro: Digite apenas números.")

# 4. DELETE (Excluir)
def excluir_medicamento():
    consultar_estoque()
    try:
        id_med = int(input("\nDigite o ID do medicamento para EXCLUIR: "))
        confirmacao = input(f"Tem certeza que deseja apagar o ID {id_med}? (S/N): ")
        
        if confirmacao.upper() == 'S':
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM medicamentos WHERE id = ?", (id_med,))
            if cursor.rowcount > 0:
                print("✅ Medicamento removido com sucesso.")
            else:
                print("❌ ID não encontrado.")
            conn.commit()
            conn.close()
        else:
            print("Operação cancelada.")
    except ValueError:
        print("❌ Erro: ID inválido.")

# --- MENU PRINCIPAL ---
def menu():
    inicializar_banco()
    while True:
        print("\n=== SISTEMA DE GESTÃO DE MEDICAMENTOS (SUS) ===")
        print("1. Adicionar Medicamento (Create)")
        print("2. Consultar Estoque (Read)")
        print("3. Atualizar Quantidade (Update)")
        print("4. Excluir Medicamento (Delete)")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            adicionar_medicamento()
        elif opcao == '2':
            consultar_estoque()
        elif opcao == '3':
            atualizar_medicamento()
        elif opcao == '4':
            excluir_medicamento()
        elif opcao == '5':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()