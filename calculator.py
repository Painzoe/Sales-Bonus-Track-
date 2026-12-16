def calculate_net_sales(total_sales, returns):
    return total_sales - returns


def calculate_achievement(net_sales, target):
    return net_sales / target * 100


def calculate_bonus(target, total_sales, returns):
    net = round(calculate_net_sales(total_sales, returns), 2)
    achievement = calculate_achievement(net, target)

    if achievement >= 120:
        rate = 0.02
    elif achievement >= 100:
        rate = 0.015
    elif achievement >= 80:
        rate = 0.01
    else:
        rate = 0

    bonus = round(net * rate, 2)
    extra = round(max(net - target, 0) * 0.025, 2)
    return {
        "net_sales": net,
        "achievement": round(achievement, 2),
        "commission_rate": rate,
        "bonus": bonus,
        "extra_bonus": extra,
        "total_bonus": round(bonus + extra, 2),
    }
