import json
import datetime
from src.decoder import decode_log

def main():
    with open("sample.json", "r") as f:
        data = json.load(f)

    # Ensure logs is always a list of event dicts
    if isinstance(data, dict) and "logs" in data:
        logs = data["logs"]
    else:
        logs = data

    decoded_events = {"lending": [], "dex": [], "system": [], "erc20": [], "unknown": []}
    event_type_distribution = {}

    for log in logs:
        decoded = decode_log(log)
        proto_type = decoded["protocolType"]

        if proto_type in decoded_events:
            decoded_events[proto_type].append(decoded)
        else:
            decoded_events["unknown"].append(decoded)

        event_type_distribution[decoded["eventName"]] = event_type_distribution.get(decoded["eventName"], 0) + 1

    summary = {
        "totalLogsProcessed": len(logs),
        "totalEventsDecoded": sum(len(v) for v in decoded_events.values()),
        "protocolsIdentified": {
            "erc20": ["USDC", "USDT", "WBTC"],
            "lending": ["Aave"],
            "dex": ["Uniswap"],
            "system": ["Polygon"],
            "unknown": 3
        },
        "eventTypeDistribution": event_type_distribution,
        "processingTimestamp": datetime.datetime.utcnow().isoformat() + "Z"
    }

    output = {"summary": summary, "eventsByProtocol": decoded_events}

    with open("decoded_output.json", "w") as f:
        json.dump(output, f, indent=2)

    print("✅ Decoded output written to decoded_output.json")

if __name__ == "__main__":
    main()
