import argparse
from typing import Literal

Fmt = Literal["text", "hex", "bin"]


def parse_bytes(value: str, fmt: Fmt) -> bytes:
    if fmt == "text":
        return value.encode("utf-8")
    if fmt == "hex":
        cleaned = value.replace(" ", "")
        return bytes.fromhex(cleaned)
    if fmt == "bin":
        cleaned = value.replace(" ", "")
        if len(cleaned) % 8 != 0:
            raise ValueError("Довжина бінарного рядка повинна бути кратна 8")
        return bytes(int(cleaned[i:i+8], 2) for i in range(0, len(cleaned), 8))
    raise ValueError(f"Невідомий формат: {fmt}")


def format_bytes(data: bytes, fmt: Fmt) -> str:
    if fmt == "text":
        return data.decode("utf-8", errors="replace")
    if fmt == "hex":
        return data.hex()
    if fmt == "bin":
        return "".join(f"{b:08b}" for b in data)
    raise ValueError(f"Невідомий формат: {fmt}")


def xor_bytes(data: bytes, gamma: bytes) -> bytes:
    if not gamma:
        raise ValueError("Гамма не може бути порожньою")
    res = bytearray()
    g_len = len(gamma)
    for i, b in enumerate(data):
        res.append(b ^ gamma[i % g_len])
    return bytes(res)


def permute_nibble(n: int) -> int:
    """(b1,b2,b3,b4) -> (b2,b1,b4,b3); n in 0..15."""
    b1 = (n >> 3) & 1
    b2 = (n >> 2) & 1
    b3 = (n >> 1) & 1
    b4 = n & 1
    return (b2 << 3) | (b1 << 2) | (b4 << 1) | b3


def permute_byte(b: int) -> int:
    high = (b >> 4) & 0xF
    low = b & 0xF
    return (permute_nibble(high) << 4) | permute_nibble(low)


def permute_bytes(data: bytes) -> bytes:
    return bytes(permute_byte(b) for b in data)


def friendberg_encrypt(data: bytes, gamma: bytes) -> bytes:
    permuted = permute_bytes(data)
    return xor_bytes(permuted, gamma)


def friendberg_decrypt(cipher: bytes, gamma: bytes) -> bytes:
    tmp = xor_bytes(cipher, gamma)
    # permute_nibble is self-inverse
    return permute_bytes(tmp)


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Комбінований шифр Френдберга (перестановка + XOR)")
    p.add_argument("mode", choices=["encrypt", "decrypt"], help="режим роботи")
    p.add_argument("--data", required=True, help="вхідні дані (plain або cipher)")
    p.add_argument("--gamma", required=True, help="гама")
    p.add_argument("--data-format", choices=["text", "hex", "bin"], default="text")
    p.add_argument("--gamma-format", choices=["text", "hex", "bin"], default="text")
    p.add_argument("--out-format", choices=["text", "hex", "bin"], default="hex", help="формат виводу")
    return p


def main() -> None:
    args = build_arg_parser().parse_args()
    try:
        data_bytes = parse_bytes(args.data, args.data_format)
        gamma_bytes = parse_bytes(args.gamma, args.gamma_format)
        if args.mode == "encrypt":
            result = friendberg_encrypt(data_bytes, gamma_bytes)
        else:
            result = friendberg_decrypt(data_bytes, gamma_bytes)
    except ValueError as exc:
        raise SystemExit(str(exc))
    print(format_bytes(result, args.out_format))


if __name__ == "__main__":
    main()
