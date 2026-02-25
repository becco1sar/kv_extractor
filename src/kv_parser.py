import re

def parse_kv_block(block: str) -> dict:
    data = {}
    for line in block.split('\n'):
        match = re.match(r'^(DmiProductUUID|gateway_mac):\s*(.+)', line.strip())
        if match:
            data[match.group(1)] = match.group(2).strip()
    return data

uuid_mac = parse_kv_block(block)
print(uuid_mac)
# {'DmiProductUUID': '21092020-2406-9156-5008-0001808cfbe3', 'gateway_mac': '00:1e:42:2d:58:9c'}
