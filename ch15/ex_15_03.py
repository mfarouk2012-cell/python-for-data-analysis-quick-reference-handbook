jan = 10200 - 1000
feb = -1000
def usd(c):
    sign = "-" if c < 0 else ""
    whole, part = divmod(abs(c), 100)
    return f"{sign}${whole}.{part:02d}"
print("Activity through 2026-02-28 UTC")
print(f"Jan {usd(jan)}, Feb {usd(feb)}")
print("Net", usd(jan + feb))
