import json
from solana.rpc.api import Client
from solders.keypair import Keypair
from solders.pubkey import Pubkey
from solders.system_program import TransferParams, transfer
from solders.message import MessageV0
from solders.transaction import VersionedTransaction

# --- KONFIGURASI ---
RPC_URL = "https://api.devnet.solana.com"
KEYPAIR_PATH = "/root/.config/solana/id.json"

def run_solana_tool():
    # 1. CEK KONEKSI
    client = Client(RPC_URL)
    if not client.is_connected():
        print("❌ Gagal terhubung ke jaringan Solana.")
        return
    print("✅ Terhubung ke Solana Devnet.")

    # 2. LOAD KEYPAIR & CEK SALDO
    try:
        with open(KEYPAIR_PATH, "r") as f:
            secret_key = json.load(f)
            keypair = Keypair.from_bytes(bytes(secret_key))
        
        pubkey = keypair.pubkey()
        balance_resp = client.get_balance(pubkey)
        balance_sol = balance_resp.value / 10**9
        print(f"📌 Wallet Anda: {pubkey}")
        print(f"💰 Saldo Saat Ini: {balance_sol} SOL")
    except Exception as e:
        print(f"❌ Error saat membaca wallet/saldo: {e}")
        return

    # 3. INPUT MANUAL
    print("\n--- Menu Pengiriman ---")
    target_input = input("Masukkan alamat wallet tujuan: ").strip()
    try:
        amount_input = float(input("Masukkan jumlah SOL yang ingin dikirim (contoh: 0.1): "))
    except ValueError:
        print("❌ Error: Jumlah SOL harus berupa angka.")
        return

    # 4. VALIDASI SALDO DAN KIRIM
    if balance_sol > amount_input:
        confirm = input(f"Konfirmasi kirim {amount_input} SOL ke {target_input}? (y/n): ")
        if confirm.lower() != 'y':
            print("❌ Transaksi dibatalkan.")
            return

        try:
            receiver = Pubkey.from_string(target_input)
            lamports = int(amount_input * 1_000_000_000) # Konversi SOL ke Lamports
            
            # Ambil blockhash terbaru
            recent_blockhash = client.get_latest_blockhash().value.blockhash
            
            # Buat instruksi transfer
            instr = transfer(TransferParams(
                from_pubkey=pubkey,
                to_pubkey=receiver,
                lamports=lamports
            ))
            
            # Susun Pesan (Standard V0)
            msg = MessageV0.try_compile(
                payer=pubkey,
                instructions=[instr],
                address_lookup_table_accounts=[],
                recent_blockhash=recent_blockhash
            )
            
            # Buat Transaksi dan Tanda Tangani
            tx = VersionedTransaction(msg, [keypair])
            
            # Kirim transaksi
            result = client.send_transaction(tx)
            print(f"✅ Transaksi Berhasil Terkirim!")
            print(f"🔗 Signature: {result.value}")
            
        except Exception as e:
            print(f"❌ Gagal mengirim SOL: {e}")
    else:
        print(f"\n⚠️ Saldo tidak mencukupi. Anda butuh {amount_input} SOL + biaya gas.")

if __name__ == "__main__":
    run_solana_tool()
