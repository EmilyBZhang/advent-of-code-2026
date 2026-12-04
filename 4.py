import itertools
import sys

barcodes = [line.strip() for line in sys.stdin.readlines()]


def is_valid(barcode: str, size: int) -> bool:
    key, *rest = map(list, itertools.batched(barcode, size))
    for section in rest:
        for i in range(size):
            if i >= len(section):
                break
            a = key[i]
            b = section[i]
            if a == b:
                continue
            if a == "?":
                key[i] = b
                continue
            if b != "?":
                return False
    return True


def calc_size(barcode: str) -> int:
    for size in range(1, len(barcode) + 1):
        if is_valid(barcode, size):
            return size


p1 = 0
for barcode in barcodes:
    p1 += calc_size(barcode)
print(p1)

p2 = calc_size("".join(barcodes))
print(p2)
