from solana.rpc.api import Client
solana_client = Client("https://warmhearted-thrumming-seed.solana-devnet.quiknode.pro/4716cccb09d950049c3904939c00c168b9f977a2/")
print(solana_client.get_slot())