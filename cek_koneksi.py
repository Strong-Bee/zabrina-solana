from solana.rpc.api import Client

client = Client("https://api.devnet.solana.com")
if client.is_connected():
    print("✅ Berhasil terhubung ke Blockchain Solana!")
else:
    print("❌ Gagal terhubung.")
