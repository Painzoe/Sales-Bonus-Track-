# Prim kuralları. Kuralları değiştirmek için sadece bu bölümü düzenlemek yeterli.
# Her satır: (en az hedef gerçekleştirme yüzdesi, komisyon oranı)
COMMISSION_TIERS = [
    (100, 0.02),  # hedef tuttu veya aşıldı: net satışın %2'si
    (90, 0.01),   # hedefe çok yaklaşıldı: net satışın %1'i
]
# Hedefi aşan tutarın bu kadarı ek prim olarak verilir.
EXTRA_BONUS_RATE = 0.025


def calculate_net_sales(total_sales, returns):
    return total_sales - returns


def calculate_achievement(net_sales, target):
    return net_sales / target * 100


def get_commission_rate(achievement):
    for min_achievement, rate in COMMISSION_TIERS:
        if achievement >= min_achievement:
            return rate
    return 0


def calculate_bonus(net_sales, commission_rate):
    return net_sales * commission_rate


def calculate_extra_bonus(net_sales, target):
    return max(net_sales - target, 0) * EXTRA_BONUS_RATE


def get_motivation(achievement):
    if achievement > 100:
        return "Harika performans! Hedefinin üzerine çıktın."
    if achievement == 100:
        return "Tebrikler! Hedefini tam olarak tutturdun."
    if achievement >= 90:
        return "Hedefe çok yaklaştın, az kaldı!"
    return "Bu ay hedefin altında kaldın. Gelecek ay daha iyisini yapabilirsin."


def calculate_result(target, total_sales, returns):
    net_sales = calculate_net_sales(total_sales, returns)
    achievement = calculate_achievement(net_sales, target)
    commission_rate = get_commission_rate(achievement)
    bonus = calculate_bonus(net_sales, commission_rate)
    extra_bonus = calculate_extra_bonus(net_sales, target)
    return {
        "net_sales": round(net_sales, 2),
        "achievement": round(achievement, 2),
        "commission_rate": commission_rate,
        "bonus": round(bonus, 2),
        "extra_bonus": round(extra_bonus, 2),
        "total_bonus": round(bonus + extra_bonus, 2),
        "motivation": get_motivation(achievement),
    }
