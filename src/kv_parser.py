import re

def parse_kv_block(block: str) -> dict:
    data = {}
    for line in block.split('\n'):
        match = re.match(r'^(DmiProductUUID|gateway_mac):\s*(.+)', line.strip())
        if match:
            data[match.group(1)] = match.group(2).strip()
    return data