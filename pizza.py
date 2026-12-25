prices = {
    "margherita": {"small": 300, "medium": 450, "large": 600},
    "pepperoni": {"small": 350, "medium": 500, "large": 700},
    "hawaiian": {"small": 400, "medium": 550, "large": 750},
    "vegetarian": {"small": 320, "medium": 470, "large": 650},
}


def pizza_sum(pizza_type, size, quantity, is_weekend, is_holiday, customer_rating):
    base = prices[pizza_type][size] * quantity
    res = base

    if is_weekend:
        res = res + base * 0.15
    if is_holiday:
        res = res + base * 0.2

    if customer_rating >= 4.8:
        res = res * 0.95
    elif customer_rating >= 4.5:
        res = res * 0.97

    return res


def dostavka(distance_km, delivery_time, weather):
    d = 0
    if distance_km <= 3:
        d = 0
    elif distance_km <= 5:
        d = 50
    elif distance_km <= 10:
        d = 100
    else:
        d = 200

    if weather == "rainy":
        d += 80
    elif weather == "snowy":
        d += 150

    h = int(delivery_time.split(":")[0])
    if h >= 23 or h < 6:
        d = d * 1.3

    return d


def calculate_pizza_delivery(
    pizza_type,
    size,
    quantity,
    distance_km,
    delivery_time,
    is_weekend,
    has_promo_code,
    promo_code,
    customer_rating,
    is_loyalty_member,
    weather,
    is_holiday,
):
    if distance_km > 15:
        return -1

    p = pizza_sum(pizza_type, size, quantity, is_weekend, is_holiday, customer_rating)
    d = dostavka(distance_km, delivery_time, weather)
    total = p + d

    if has_promo_code == True:
        if promo_code == "WELCOME10":
            total = total * 0.9
        elif promo_code == "VIP20":
            if customer_rating >= 4.5:
                total = total * 0.8
        elif promo_code == "COMBO15":
            if quantity >= 3:
                total = total * 0.85
        elif promo_code == "HAPPY":
            if is_holiday:
                total = total * 0.75

    if is_loyalty_member:
        total = total * 0.95

    return round(total)

