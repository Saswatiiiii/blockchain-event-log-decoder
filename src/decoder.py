import json
from src.protocol_registry import PROTOCOLS
from src.signature_registry import SIGNATURES
from src.utils import safe_address, safe_int, short

def decode_log(log):
    contract = PROTOCOLS.get(log["address"].lower(), {"name": "Unknown", "type": "unknown"})
    sig = log["topics"][0] if log["topics"] else None

    event_info = SIGNATURES.get(sig, {"name": "Unknown Event", "inputs": []})
    event_name = event_info["name"]

    decoded = {
        "transactionHash": log["transactionHash"],
        "blockNumber": log["blockNumber"],
        "logIndex": log["logIndex"],
        "protocol": contract["name"],
        "protocolType": contract["type"],
        "contractAddress": log["address"],
        "eventName": event_name,
        "eventSignature": sig,
    }

    # ERC20 Transfer
    if event_name == "Transfer":
        decoded["decodedData"] = {
            "from": safe_address(log["topics"][1]),
            "to": safe_address(log["topics"][2]),
            "value": str(safe_int(log["data"]))
        }
        decoded["humanReadable"] = {
            "action": f"Transfer of {safe_int(log['data'])/1e6:.2f} tokens",
            "from": short(safe_address(log["topics"][1])),
            "to": short(safe_address(log["topics"][2])),
        }

    # ERC20 Approval
    elif event_name == "Approval":
        decoded["decodedData"] = {
            "owner": safe_address(log["topics"][1]),
            "spender": safe_address(log["topics"][2]),
            "value": str(safe_int(log["data"]))
        }
        decoded["humanReadable"] = {
            "action": f"Approval of {safe_int(log['data'])/1e6:.2f} tokens",
            "owner": short(safe_address(log["topics"][1])),
            "spender": short(safe_address(log["topics"][2])),
        }

    # Unknown Event
    else:
        decoded["rawData"] = {
            "topics": log["topics"],
            "data": log["data"]
        }

    return decoded
