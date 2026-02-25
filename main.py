
from kv_parser import parse_kv_block

block = "" #Extracted from Field Report using broadsign api
uuid_mac = parse_kv_block(block)
print(uuid_mac)
# {'DmiProductUUID': '21092020-2406-9156-5008-0001808cfbe3', 'gateway_mac': '00:1e:42:2d:58:9c'}
