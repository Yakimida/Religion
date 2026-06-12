import json
import math
import random

def run_religion_stock_exchange():
    json_filename = 'christianity-v1.json'

    # 1. Загружаем новую базу данных с ветками
    try:
        with open(json_filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Ошибка: Файл {json_filename} не найден.")
        return

    supply = 1000000
    k_coefficient = 1000  

    for ticker, info in data.items():
        # Слегка колеблем тренды и новости для эмуляции рынка
        info["trend_score"] = max(10, min(100, info["trend_score"] + random.randint(-5, 5)))
        info["news_mentions"] = max(1000, int(info["news_mentions"] * random.uniform(0.9, 1.1)))
        
        # --- Вычисление ваших 14 формул для КОРНЕВОЙ религии ---
        f_followers = info["followers"]
        a_age = math.log10(info["years"] + 1)
        g_geo = info["countries"] / 195.0
        t_temples = math.log10(info["churches"] + 1)
        h_heritage = math.log10(info["historic_sites"] + 1)
        u_edu = math.log10(info["schools"] + 1)
        
        w_trends = info["trend_score"] / 100.0
        m_media = math.log10(info["news_mentions"] + 1)

        # Культурный индекс (C) и Капитализация (MC)
        c_cultural = 0.35 * t_temples + 0.25 * h_heritage + 0.20 * u_edu + 0.20 * m_media
        mc = (f_followers ** 0.5) * (a_age ** 0.2) * (g_geo ** 0.1) * (c_cultural ** 0.2) * (w_trends ** 0.1)

        # Дневное изменение курса (Δ) по формуле №13
        delta_w = random.uniform(-0.04, 0.04)
        delta_m = random.uniform(-0.05, 0.05)
        delta_f = random.uniform(-0.001, 0.001)
        delta = 0.5 * delta_w + 0.3 * delta_m + 0.2 * delta_f

        # Итоговая базовая цена родительского токена
        calculated_base_price = (mc * k_coefficient) / supply
        final_parent_price = round(calculated_base_price * (1 + delta), 2)

        # Записываем данные в корень
        info["market_cap"] = round(mc, 2)
        info["price"] = final_parent_price
        info["delta"] = round(delta, 4)

        print(f"[{ticker}] {info['name']}: Parent Price = ${final_parent_price}")

        # --- АВТОМАТИЧЕСКИЙ РАСЧЕТ ДОЧЕРНИХ ВЕТОК (БРАНЧЕЙ) ---
        if "branches" in info and len(info["branches"]) > 0:
            branches = info["branches"]
            total_allocated_price = 0.0
            
            # Проходим по всем дочкам, кроме последней, чтобы поделить цену пропорционально followers
            for i in range(len(branches) - 1):
                branch = branches[i]
                # Доля последователей бранча от общего числа
                share = branch["followers"] / f_followers
                branch_price = round(final_parent_price * share, 2)
                branch["price"] = branch_price
                
                # Дочке даем случайную дельту вокруг родительской, чтобы они дышали отдельно
                branch["delta"] = round(delta + random.uniform(-0.02, 0.02), 4)
                total_allocated_price += branch_price
                print(f"  └──Sub-asset [{branch['ticker']}] {branch['name']}: ${branch_price}")

            # Последней дочке отдаем точный остаток, чтобы сумма ВСЕГДА была равна 100% корневой цены
            last_branch = branches[-1]
            last_branch["price"] = round(final_parent_price - total_allocated_price, 2)
            last_branch["delta"] = round(delta + random.uniform(-0.02, 0.02), 4)
            print(f"  └──Sub-asset [{last_branch['ticker']}] {last_branch['name']}: ${last_branch['price']} (остаток)")

    # 3. Перезаписываем JSON, сохраняя структуру веток
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Вложенная база данных успешно обновлена.")

if __name__ == "__main__":
    run_religion_stock_exchange()
