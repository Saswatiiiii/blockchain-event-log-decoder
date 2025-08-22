# Mapping of known contract addresses to protocol metadata
# You can extend this with more Polygon/Aave/Uniswap addresses later

PROTOCOLS = {
    # -------- ERC20 Tokens --------
    "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48": {"name": "USDC", "type": "erc20"},
    "0xdac17f958d2ee523a2206206994597c13d831ec7": {"name": "USDT", "type": "erc20"},
    "0x2260fac5e5542a773aa44fbcfedf7c193bc2c599": {"name": "WBTC", "type": "erc20"},
    "0x0000000000000000000000000000000000001010": {"name": "Polygon", "type": "system"},  # MATIC system contract

    # -------- Lending Protocols --------
    "0x7d2768de32b0b80b7a3454c06bdac94a69ddc7a9": {"name": "Aave", "type": "lending"},   # Aave V2 LendingPool
    "0x3dfd10ad896d0c8d09d3d0b11bfa7aee06a14a0c": {"name": "Compound", "type": "lending"},  # Example Compound

    # -------- DEX Protocols --------
    "0x1f98431c8ad98523631ae4a59f267346ea31f984": {"name": "Uniswap", "type": "dex"},
    "0xc36442b4a4522e871399cd717abdd847ab11fe88": {"name": "Uniswap V3 Positions", "type": "dex"},
    "0xd9e1ce17f2641f24ae83637ab66a2cca9c378b9f": {"name": "SushiSwap", "type": "dex"},
}

def get_protocol(address: str):
    """
    Lookup function for protocol registry.
    Normalizes address to lowercase before checking.
    """
    if not address:
        return {"name": "Unknown", "type": "unknown"}
    return PROTOCOLS.get(address.lower(), {"name": "Unknown", "type": "unknown"})
