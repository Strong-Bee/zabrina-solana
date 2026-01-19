import json
from solana.rpc.api import Client
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solana.rpc.types import TokenAccountOpts

# --- KONFIGURASI ---
RPC_URL = "https://api.devnet.solana.com"
KEYPAIR_PATH = "/root/.config/solana/id.json"
ZABRINA_MINT = "8wUZ7vyjuRfqKJuUZfFvPsdKwupweYxfhRHRdW9MQEzk"

client = Client(RPC_URL)

def get_token_balance(wallet_address, mint_address):
    try:
        # Menambahkan TokenAccountOpts dengan encoding 'base64' atau 'jsonParsed'
        opts = TokenAccountOpts(mint=Pubkey.from_string(mint_address))
        
        response = client.get_token_accounts_by_owner(
            Pubkey.from_string(wallet_address),
            opts
        )
        
        if not response.value:
            return 0
        
        # Ambil saldo menggunakan pubkey akun token yang ditemukan
        token_account_pubkey = response.value[0].pubkey
        balance_resp = client.get_token_account_balance(token_account_pubkey)
        
        return balance_resp.value.ui_amount
    except Exception as e:
        print(f"❌ Error detail: {e}")
        return 0

# Load Keypair Anda
with open(KEYPAIR_PATH, "r") as f:
    keypair = Keypair.from_bytes(bytes(json.load(f)))

my_pubkey = str(keypair.pubkey())
saldo_zab = get_token_balance(my_pubkey, ZABRINA_MINT)

print(f"\n--- ZABRINA TOKEN MANAGER ---")
print(f"📌 Wallet Utama: {my_pubkey}")
print(f"💎 Saldo Zabrina Token: {saldo_zab} ZAB")
print(f"-----------------------------")
