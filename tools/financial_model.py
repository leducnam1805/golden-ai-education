"""Mô hình tài chính 2027 của GOLDEN AI EDUCATION. Đơn vị: nghìn đồng.

Mọi giá trị trong ASSUMPTIONS và SCENARIOS là giả định, trừ khi có ghi nguồn
trong 10_FINANCIAL_PLAN.md. Chạy: python3 tools/financial_model.py
"""

COURSE_PRICE = 1200
SESSIONS = 8
TEACHER_AND_ROOM_PER_SESSION = 350
MATERIAL_PER_STUDENT = 60
CENTER_PRICE = 399
AI_PER_CENTER_MONTH = 80
SUPPORT_PER_CENTER_MONTH = 50
PAYMENT_FEE = 0.02
MVP_PERSON_MONTHS = 4
DEV_MONTHLY_MARKET_RATE = 34500

# Năm khóa: khóa 1 kết thúc trong Q2, doanh thu ghi theo quý khai giảng.
COURSE_QUARTER = ["Q1", "Q2", "Q2", "Q3", "Q4"]
QUARTERS = ["Q1", "Q2", "Q3", "Q4"]

SCENARIOS = {
    "Thận trọng": {
        "students": [12, 14, 20, 16, 16],
        "class_size": [4, 4, 4, 4, 4],
        "centers": [1, 1, 2, 3, 4, 5],
        "fixed": {"Pháp lý, nhãn hiệu": [15000, 5000, 0, 0],
                  "Thiết bị": [0, 0, 0, 0],
                  "Marketing": [2000, 3000, 3000, 2000],
                  "Hạ tầng, công cụ": [1600, 2000, 2000, 2000],
                  "Hỗ trợ bán thời gian": [0, 0, 0, 0],
                  "Hành chính, dự phòng": [2000, 2000, 2000, 2000]},
        "churn": 0.10, "cac": 2500},
    "Cơ sở": {
        "students": [20, 24, 36, 30, 32],
        "class_size": [4, 6, 6, 6, 6],
        "centers": [2, 4, 6, 9, 12, 15],
        "fixed": {"Pháp lý, nhãn hiệu": [15000, 10000, 0, 0],
                  "Thiết bị": [0, 14000, 0, 0],
                  "Marketing": [3000, 5000, 6000, 6000],
                  "Hạ tầng, công cụ": [2500, 2500, 2500, 3000],
                  "Hỗ trợ bán thời gian": [0, 0, 9000, 9000],
                  "Hành chính, dự phòng": [3000, 3000, 3000, 3000]},
        "churn": 0.05, "cac": 1500},
    "Tăng trưởng": {
        "students": [24, 36, 60, 50, 56],
        "class_size": [4, 6, 8, 8, 8],
        "centers": [4, 8, 13, 18, 24, 30],
        "fixed": {"Pháp lý, nhãn hiệu": [15000, 10000, 0, 0],
                  "Thiết bị": [0, 28000, 0, 0],
                  "Marketing": [5000, 10000, 12000, 13000],
                  "Hạ tầng, công cụ": [2500, 3500, 4000, 4500],
                  "Hỗ trợ bán thời gian": [0, 15000, 15000, 15000],
                  "Hành chính, dự phòng": [3000, 4000, 4000, 4000]},
        "churn": 0.03, "cac": 1200},
}


def course_contribution(size):
    """Lãi góp trên một học sinh trước marketing."""
    return (COURSE_PRICE * (1 - PAYMENT_FEE) - MATERIAL_PER_STUDENT
            - TEACHER_AND_ROOM_PER_SESSION * SESSIONS / size)


def center_contribution(ai=AI_PER_CENTER_MONTH):
    return CENTER_PRICE * (1 - PAYMENT_FEE) - ai - SUPPORT_PER_CENTER_MONTH


def run(s):
    q = {k: {"course": 0, "saas": 0, "contribution": 0} for k in QUARTERS}
    for n, size, quarter in zip(s["students"], s["class_size"], COURSE_QUARTER):
        q[quarter]["course"] += n * COURSE_PRICE
        q[quarter]["contribution"] += n * course_contribution(size)
    for i, n in enumerate(s["centers"]):
        quarter = "Q3" if i < 3 else "Q4"
        q[quarter]["saas"] += n * CENTER_PRICE
        q[quarter]["contribution"] += n * center_contribution()
    cum = low = 0
    for i, k in enumerate(QUARTERS):
        q[k]["fixed"] = sum(v[i] for v in s["fixed"].values())
        q[k]["cash"] = q[k]["contribution"] - q[k]["fixed"]
        cum += q[k]["cash"]
        low = min(low, cum)
        q[k]["cum"] = cum
    return q, low


if __name__ == "__main__":
    for size in (4, 6, 8):
        c = course_contribution(size)
        print(f"Lớp {size} em: lãi góp {c:.0f}/em, {c / COURSE_PRICE:.0%}")
    c = center_contribution()
    print(f"Trung tâm: lãi góp {c:.0f}/tháng, {c / CENTER_PRICE:.0%}; AI rẻ: {center_contribution(8):.0f}")
    for name, s in SCENARIOS.items():
        q, low = run(s)
        print(f"\n== {name}: {sum(s['students'])} lượt học sinh, {sum(s['centers'])} tháng-trung tâm")
        for k, v in q.items():
            print(k, {a: round(b) for a, b in v.items()})
        tot = {a: round(sum(v[a] for v in q.values())) for a in ("course", "saas", "contribution", "fixed", "cash")}
        print("Năm", tot, "đáy tiền mặt", round(low), "chi phí theo mục", {a: sum(b) for a, b in s["fixed"].items()})
        ltv = c / s["churn"]
        print(f"LTV {ltv:.0f}, CAC {s['cac']}, LTV/CAC {ltv / s['cac']:.1f}, hoàn vốn {s['cac'] / c:.1f} tháng")
        print("Sau công phát triển", round(tot["cash"] - MVP_PERSON_MONTHS * DEV_MONTHLY_MARKET_RATE))
    need = DEV_MONTHLY_MARKET_RATE + 5000
    print(f"\nNuôi một lập trình viên và 5 triệu chi phí khác: {need / c:.0f} trung tâm")
