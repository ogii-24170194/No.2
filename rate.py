import requests
import os

# ===== API設定 =====
API_KEY = "ecd6ba46a78131821461252a"  # ★ 実際の運用では環境変数などで管理！
BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/JPY"

def get_exchange_rates():
    """為替レートをAPIから取得"""
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        data = response.json()
        if data["result"] == "success":
            return data["conversion_rates"]
        else:
            print("APIエラー:", data["error-type"])
            return None
    else:
        print("通信エラー:", response.status_code)
        return None

def convert_currency(amount, from_currency, to_currency, rates):
    """通貨換算処理"""
    if from_currency == "JPY":
        return amount * rates[to_currency]
    elif to_currency == "JPY":
        return amount / rates[from_currency]
    else:
        # JPYを経由した換算
        return amount / rates[from_currency] * rates[to_currency]

def main():
    print("=== 通貨換算アプリ（Exchange Rate API v6）===")
    print("モードを選択してください：")
    print("1: 円 → ウォン (JPY → KRW)")
    print("2: 円 → シンガポールドル (JPY → SGD)")
    print("3: ウォン → 円 (KRW → JPY)")
    print("4: シンガポールドル → 円 (SGD → JPY)")

    mode = input("モード番号を入力: ")
    amount = float(input("金額を入力してください: "))

    rates = get_exchange_rates()
    if rates is None:
        return

    if mode == "1":
        result = convert_currency(amount, "JPY", "KRW", rates)
        print(f"{amount:.2f} 円 = {result:.2f} ウォン")
    elif mode == "2":
        result = convert_currency(amount, "JPY", "SGD", rates)
        print(f"{amount:.2f} 円 = {result:.2f} シンガポールドル")
    elif mode == "3":
        result = convert_currency(amount, "KRW", "JPY", rates)
        print(f"{amount:.2f} ウォン = {result:.2f} 円")
    elif mode == "4":
        result = convert_currency(amount, "SGD", "JPY", rates)
        print(f"{amount:.2f} シンガポールドル = {result:.2f} 円")
    else:
        print("無効なモードです。")

if __name__ == "__main__":
    main()
