from dataclasses import dataclass
from typing import Optional
from construct import Flag, Int64ul, Padding, Struct
from solders.pubkey import Pubkey
from spl.token.instructions import get_associated_token_address
from dotenv import load_dotenv
import os, sys
from solana.rpc.api import Client

sys.path.append("/home/thedragonzonex/projects")

# Load .env file explicitly from the root directory
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

RPC_HTTPS_URL = os.getenv("RPC_URL")
client = Client(RPC_HTTPS_URL)

from pumptest.utils.constants import PUMP_FUN_PROGRAM


@dataclass
class CoinData:
    mint: Pubkey
    bonding_curve: Pubkey
    associated_bonding_curve: Pubkey
    virtual_token_reserves: int
    virtual_sol_reserves: int
    token_total_supply: int
    complete: bool


def get_virtual_reserves(bonding_curve: Pubkey):
    bonding_curve_struct = Struct(
        Padding(8),
        "virtualTokenReserves" / Int64ul,
        "virtualSolReserves" / Int64ul,
        "realTokenReserves" / Int64ul,
        "realSolReserves" / Int64ul,
        "tokenTotalSupply" / Int64ul,
        "complete" / Flag
    )

    try:
        account_info = client.get_account_info(bonding_curve)
        if account_info.value is None:
            print (f"❌ Konto {bonding_curve} nie istnieje lub brak dostępu!")
            return None
        print(f"info dla {bonding_curve}: {account_info}")
        data = account_info.value.data
        print(f"Dane konta: {data}")
        parsed_data = bonding_curve_struct.parse(data)
        print(f"sparsowane: {parsed_data}")
        return parsed_data
    except Exception as e:
        print(e)
        return None


def derive_bonding_curve_accounts(mint_str: str):
    try:
        mint = Pubkey.from_string(mint_str)
        print (f"Mint: {mint}")

        bonding_curve, _ = Pubkey.find_program_address(
            ["bonding-curve".encode(), bytes(mint)],
            PUMP_FUN_PROGRAM
        )
        print(f"Bonding curve: {bonding_curve}")

        associated_bonding_curve = get_associated_token_address(bonding_curve, mint)
        print(f"Assiociated bonding curve: {associated_bonding_curve}")
        
        return bonding_curve, associated_bonding_curve
    except Exception as e:
        print(e)
        return None, None


def get_coin_data(mint_str: str) -> Optional[CoinData]:
    bonding_curve, associated_bonding_curve = derive_bonding_curve_accounts(mint_str)
    if bonding_curve is None or associated_bonding_curve is None:
        return None

    virtual_reserves = get_virtual_reserves(bonding_curve)
    if virtual_reserves is None:
        return None

    try:
        return CoinData(
            mint=Pubkey.from_string(mint_str),
            bonding_curve=bonding_curve,
            associated_bonding_curve=associated_bonding_curve,
            virtual_token_reserves=int(virtual_reserves.virtualTokenReserves),
            virtual_sol_reserves=int(virtual_reserves.virtualSolReserves),
            token_total_supply=int(virtual_reserves.tokenTotalSupply),
            complete=bool(virtual_reserves.complete),
        )
    except Exception as e:
        print(e)
        return None


def sol_for_tokens(sol_spent, sol_reserves, token_reserves):
    new_sol_reserves = sol_reserves + sol_spent
    new_token_reserves = (sol_reserves * token_reserves) / new_sol_reserves
    token_received = token_reserves - new_token_reserves
    return round(token_received)


def tokens_for_sol(tokens_to_sell, sol_reserves, token_reserves):
    new_token_reserves = token_reserves + tokens_to_sell
    new_sol_reserves = (sol_reserves * token_reserves) / new_token_reserves
    sol_received = sol_reserves - new_sol_reserves
    return sol_received



