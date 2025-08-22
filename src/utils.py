from eth_utils import to_checksum_address

def safe_address(hexstr):
    try:
        return to_checksum_address("0x" + hexstr[-40:])
    except:
        return None

def safe_int(hexstr):
    try:
        return int(hexstr, 16)
    except:
        return 0

def short(addr):
    return addr[:6] + "..." + addr[-4:] if addr else None
