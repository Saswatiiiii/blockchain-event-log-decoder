from src.decoder import decode_log

def test_transfer_event():
    log = {
        "address": "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48",
        "blockNumber": 100,
        "transactionHash": "0x123",
        "logIndex": 1,
        "topics": [
            "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef",
            "0x0000000000000000000000001111111111111111111111111111111111111111",
            "0x0000000000000000000000002222222222222222222222222222222222222222",
        ],
        "data": "0x0000000000000000000000000000000000000000000000000000000000989680"
    }
    decoded = decode_log(log)
    assert decoded["eventName"] == "Transfer"
    assert decoded["decodedData"]["value"] == str(10000000)
