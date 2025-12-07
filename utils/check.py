from solders.keypair import Keypair
from solders.pubkey import Pubkey
import base58

klucz="4ZtnZyFvbaibGvH32MJi64DHv6nSkB1c24LFK3jRKrxHK9uLYBW4GTWTtGURUA7exittxxEZhDfM4wHpd4HgZ4M6"

klucz_bajty = base58.b58decode(klucz)

para = Keypair.from_bytes(klucz_bajty)

adres_konta = para.pubkey()

print(f"Adres: {adres_konta}")
