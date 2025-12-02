# Лабораторна 6 — шифри з гамуванням

Скрипти для двох алгоритмів: звичайне накладання двійкової гами та комбінований шифр Френдберга (перестановка + гамування).

## Файли
- `gamma_cipher.py` — XOR-шифр з повторюваною гамою. Підтримує формати `text`, `hex`, `bin` (бітові рядки кратні 8). Режими: `encrypt`/`decrypt`.
- `friendberg_cipher.py` — комбінований шифр Френдберга: перестановка бітів у кожному півбайті `(b1,b2,b3,b4) -> (b2,b1,b4,b3)` та гамування XOR з повторюваною гамою. Також підтримує формати `text`/`hex`/`bin` і режими `encrypt`/`decrypt`.

## Приклади

Звичайне гамування (XOR):
```bash
python gamma_cipher.py encrypt --data HELLO --gamma KEY --out-format hex
python gamma_cipher.py decrypt --data 030015070a --data-format hex --gamma KEY --out-format text
```

Приклад з методички (бітові рядки 8 біт):
```bash
python friendberg_cipher.py encrypt --data 10011100 --gamma 01101001 --data-format bin --gamma-format bin --out-format bin
# -> 00000101
python friendberg_cipher.py decrypt --data 00000101 --gamma 01101001 --data-format bin --gamma-format bin --out-format bin
# -> 10011100
```

## Вимоги
- Python 3.10+
- Зовнішніх залежностей немає.
