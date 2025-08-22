# Blockchain Event Log Decoder

## 📌 Overview
This project decodes raw blockchain event logs into **human-readable format**.  
It supports ERC20 Transfers/Approvals, basic DEX/Lending events, and gracefully falls back to raw data for unknown events.

The logs are taken from the provided **sample.json** dataset (Polygon blockchain).

---

## ✨ Features
- 🔎 **Protocol identification** (ERC20 tokens, Uniswap, Aave, Polygon System)  
- 🏷 **Event signature recognition** from `topics[0]`  
- 🧩 **Universal decoding** for ERC20 Transfers & Approvals  
- 📦 **Fallback decoding** for unknown events  
- 📊 **Summary analytics** (event distribution, protocol usage)  

---

## ⚙️ Installation
Clone the repo and install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage
Run the decoder on the provided dataset:

```bash
python main.py
```

This will generate two files:
```
decoded_output.json → raw decoded events (direct output from the decoder)
decoded_output_polished.json → enriched version with human-readable summaries and an analytics summary
```

Sample polished output:
```json
{
  "summary": {
    "totalLogsProcessed": 162,
    "totalEventsDecoded": 145,
    "protocolsIdentified": {
      "erc20": ["USDC", "USDT", "WBTC"],
      "lending": ["Aave"],
      "dex": ["Uniswap"],
      "system": ["Polygon"],
      "unknown": 3
    },
    "eventTypeDistribution": {
      "Transfer": 45,
      "Approval": 23,
      "Unknown": 39
    },
    "processingTimestamp": "2025-08-21T10:00:00Z"
  },
  "eventsByProtocol": { ... }
}
```

---

## 🧪 Testing
Run unit tests with:

```bash
pytest -q
```

---

## 📂 Project Structure
```
web3-ai-assignment-1/
│── sample.json                # Provided dataset
│── main.py                    # Entry point
│── requirements.txt           # Dependencies
│── README.md                  # Documentation
│── decoded_output.json        # Raw decoded events
│── decoded_output_polished.json # Human-readable + summary
│
├── src/
│   ├── protocol_registry.py   # Known protocol mapping
│   ├── signature_registry.py  # Event signature mapping
│   ├── decoder.py             # Core decoder logic
│   ├── utils.py               # Helper functions
│
└── tests/
    └── test_decoder.py        # Unit tests
```

---

## 🚀 Notes
- Only ERC20 + some known protocols are decoded in this version.  
- Unknown events are included with raw topics/data.  
- Easily extendable by updating:
  - `src/protocol_registry.py` → add new protocol addresses  
  - `src/signature_registry.py` → add new event signatures  

---

## 👨‍💻 Author
Assignment submission for **Web3-AI Assignment 1**  
