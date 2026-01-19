from solana.rpc.api import Client
from solders.pubkey import Pubkey

# Hubungkan ke Devnet
client = Client("https://api.devnet.solana.com")

# Alamat dompet Anda
pubkey = Pubkey.from_string("FzWsre864vpVmYP2dNwMm69R88xBQhwAXGRaQjZLWEzM")

# Ambil Saldo
balance = client.get_balance(pubkey)
print(f"Saldo Dompet: {balance.value / 10**9} SOL")
