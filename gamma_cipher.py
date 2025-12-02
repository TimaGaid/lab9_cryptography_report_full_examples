import argparse
from typing import Literal

Fmt = Literal["text", "hex", "bin"]


def xor_bytes(data: bytes, gamma: bytes) -> bytes:
    if not gamma:
        raise ValueError("Гамма не може бути порожньою")
    res = bytearray()
    g_len = len(gamma)
    for i, b in enumerate(data):
        res.append(b ^ gamma[i % g_len])
    return bytes(res)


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


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Шифр XOR з повторюваною гамою")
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
        result = xor_bytes(data_bytes, gamma_bytes)
    except ValueError as exc:
        raise SystemExit(str(exc))

    print(format_bytes(result, args.out_format))


if __name__ == "__main__":
    main()
