#pobiera dane o tokenie:
import sys, os

sys.path.append("/home/thedragonzonex/projects")

from solana.rpc.api import Client, Keypair
from pumptest.utils.constants import *
from utils.coin_data import get_coin_data
from dotenv import load_dotenv
from tabulate import tabulate


# Load.env file
load_dotenv()

# config = dotenv_values(".env")
UNIT_BUDGET= os.getenv("UNIT_BUDGET")
UNIT_PRICE= os.getenv("UNIT_PRICE")
RPC_HTTPS_URL= os.getenv("RPC_URL")

if not all([UNIT_BUDGET, UNIT_PRICE, RPC_HTTPS_URL]):
    print("Uzupełnij plik .env")
    sys.exit(1)

client = Client(os.getenv("RPC_URL"))

def pobierz_dane_tokena(mint_address: str):
    print(f"Próba pobrania danych: {mint_address}")
    try:
        
        dane_tokena = get_coin_data(mint_address)  
        if not dane_tokena:
            print("błąd połączenia")
            return False, "brak komunikacji z RPC"
        
        if dane_tokena.complete is not None and bool(dane_tokena.complete):
            print(f"Ten token już przeszedł na Raydium: {dane_tokena.complete}")
            return False, "już na raydium"
        
        
        print(f"Pobrany mint: {dane_tokena.mint}")
        return dane_tokena, "Ok."
    
    except Exception as e:
        print(f"Błąd ogólny: {e}")
        return None, "Ogólny"


