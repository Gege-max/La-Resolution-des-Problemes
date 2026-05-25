transactions = [500, 1200, 15000, 300, 70000, 250, 9000]

nombre_suspecte = 0
transaction_suspecte = []
plus_danger = 0

for transaction in transactions:

    if transaction > 10000 or transaction < 400:

        nombre_suspecte += 1

        transaction_suspecte.append(transaction)

        if transaction > plus_danger:
            plus_danger = transaction

pourcentage = nombre_suspecte / len(transactions) * 100

print("Le nombre de transaction suspecte est :", nombre_suspecte)

print("La liste des transactions suspectes est :", transaction_suspecte)

print(f"Le pourcentage suspect est : {pourcentage}%")

print("La transaction la plus dangereuse est :", plus_danger)