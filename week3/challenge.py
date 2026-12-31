
from chain import *

new_transactions = [
    tx("Meena", "Asha", 10),
    tx("Ravi", "Asha", 5)
]

chain.append(mine(3, new_transactions, chain[-1]["hash"]))

show(chain)
print(validate(chain))
print(balances(chain))