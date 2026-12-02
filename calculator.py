def calculate_net_sales(total_sales, returns):
    return total_sales - returns


def calculate_achievement(net_sales, target):
    return net_sales / target * 100
