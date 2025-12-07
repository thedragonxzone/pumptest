
def przelicz_wielkosc(token, sol):
    try:
        sol_dec = 1e9
        token_dec = 1e6
        VTR = token / token_dec
        VSR = sol / sol_dec
        
        return VTR, VSR
    except Exception as e:
        print(f"Błąd: {e}")
        return False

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

