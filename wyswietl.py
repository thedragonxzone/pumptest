import sys, os
sys.path.append("/home/thedragonzonex/projects")

from tabulate import tabulate
from pobierz import *
from przelicz import *
from utils.coin_data import *


# -----------------------------------------------------------------

if __name__ == '__main__':
    mint_address = "MMshTxJdeRao2NpiLdfhCWYtbu8MQ2CRzjPxrA5pump"
    dane_tokena, status = pobierz_dane_tokena(mint_address)
    VTR, VSR, = przelicz_wielkosc(token=dane_tokena.virtual_token_reserves, sol=dane_tokena.virtual_sol_reserves)
    ilosc_solany=0.1
    slippage=5
    kupno = sol_for_tokens(ilosc_solany, VSR, VTR)
    amount = sol_for_tokens(ilosc_solany, VSR, VTR)
    amount = int(amount * token_dec)
    slippage_adjustment = 1 + (slippage / 100)
    max_sol_cost = int((sol_in * slippage_adjustment) * sol_dec)
    
    # tu jak zajrze do tamtego skryptu - sprzedaz = tokens_for_sol()

    dane = [
        ["mint",dane_tokena.mint],
        ["supply",f"{dane_tokena.token_total_supply:,}"],
        ["V_token_reserve",f"{VTR:,}"],
        ["V_sol_reserve",f"{VSR:,}"],
        ["kupno za 0.1 solany",f"{kupno}",
         "sol w dolarach",f"{sol_dol}",
         "token w dol",f"{tok_dol}"]
    ]
    print(tabulate(dane))