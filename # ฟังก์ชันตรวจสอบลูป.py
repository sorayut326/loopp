# ฟังก์ชันตรวจสอบลูป
def check_loop(r):
    count = 0
    last = None
    for i in r:
        count += 1
        last = i
    return count, last

# รายการลูปที่โจทย์กำหนด
loops = [
    ("range(1, 101)", range(1, 101)),
    ("range(7, 77, 7)", range(7, 77, 7)),
    ("range(20, 1, -2)", range(20, 1, -2)),
    ("range(2, 18, 3)", range(2, 18, 3)),
    ("range(55, 0, -11)", range(55, 0, -11)),
    ("range(1, 0)", range(1, 0))
]

# แสดงผล
for name, r in loops:
    count, last = check_loop(r)
    print(f"{name:15} → {count} รอบ, ค่าสุดท้ายของ i = {last}")
