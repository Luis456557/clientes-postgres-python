import psycopg2

conn = psycopg2.connect(
    "dbname=clientes_db user=postgres password=98005891 host=localhost port=5432"
)

cursor = conn.cursor()

while True:
    print("\n📌 MENU")
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Atualizar saldo")
    print("4 - Deletar cliente")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        saldo = float(input("Saldo: "))

        cursor.execute(
            "INSERT INTO clientes (nome, idade, saldo) VALUES (%s, %s, %s)",
            (nome, idade, saldo)
        )
        conn.commit()
        print("✅ Cliente cadastrado!")

    elif opcao == "2":
        cursor.execute("SELECT id, nome, idade, saldo FROM clientes;")
        clientes = cursor.fetchall()

        print("\n📋 CLIENTES")
        for c in clientes:
            print(f"ID {c[0]} | {c[1]} | {c[2]} anos | R$ {c[3]:.2f}")

    elif opcao == "3":
        id_cliente = int(input("ID do cliente: "))
        novo_saldo = float(input("Novo saldo: "))

        cursor.execute(
            "UPDATE clientes SET saldo = %s WHERE id = %s",
            (novo_saldo, id_cliente)
        )
        conn.commit()
        print("🔄 Saldo atualizado!")

    elif opcao == "4":
        id_cliente = int(input("ID do cliente: "))

        cursor.execute(
            "DELETE FROM clientes WHERE id = %s",
            (id_cliente,)
        )
        conn.commit()
        print("🗑️ Cliente removido!")

    elif opcao == "5":
        print("👋 Saindo...")
        break

    else:
        print("❌ Opção inválida")

cursor.close()
conn.close()
# Certifique-se de substituir 'SuaSenhaAqui' pela senha correta do seu banco de dados PostgreSQL.