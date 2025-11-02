python -m venv venv
source venv/bin/activate # или venv\Scripts\activate на Windows
pip install -r requirements.txt


# запустить ноутбук (если нужно)
jupyter lab


# или запустить приложение
streamlit run app/streamlit_app.py


# Пример тестовых данных
🧾 Пример 1 — “Экономный клиент”
test_client_1 = {
    "BALANCE": 500,
    "BALANCE_FREQUENCY": 0.8,
    "PURCHASES": 300,
    "ONEOFF_PURCHASES": 50,
    "INSTALLMENTS_PURCHASES": 250,
    "CASH_ADVANCE": 0,
    "PURCHASES_FREQUENCY": 0.3,
    "ONEOFF_PURCHASES_FREQUENCY": 0.1,
    "PURCHASES_INSTALLMENTS_FREQUENCY": 0.25,
    "CASH_ADVANCE_FREQUENCY": 0.0,
    "CASH_ADVANCE_TRX": 0,
    "PURCHASES_TRX": 10,
    "CREDIT_LIMIT": 2000,
    "PAYMENTS": 400,
    "MINIMUM_PAYMENTS": 300,
    "PRCFULL_PAYMENT": 0.8,
    "TENURE": 12
}


💡 Ожидаемо попадёт в сегмент “Экономные пользователи” или похожий кластер с низкими расходами.

💳 Пример 2 — “Активный транжира”
test_client_2 = {
    "BALANCE": 8000,
    "BALANCE_FREQUENCY": 0.98,
    "PURCHASES": 12000,
    "ONEOFF_PURCHASES": 7000,
    "INSTALLMENTS_PURCHASES": 5000,
    "CASH_ADVANCE": 1000,
    "PURCHASES_FREQUENCY": 0.95,
    "ONEOFF_PURCHASES_FREQUENCY": 0.7,
    "PURCHASES_INSTALLMENTS_FREQUENCY": 0.8,
    "CASH_ADVANCE_FREQUENCY": 0.2,
    "CASH_ADVANCE_TRX": 3,
    "PURCHASES_TRX": 100,
    "CREDIT_LIMIT": 10000,
    "PAYMENTS": 9000,
    "MINIMUM_PAYMENTS": 500,
    "PRCFULL_PAYMENT": 0.4,
    "TENURE": 12
}


💡 Должен попасть в кластер “Активные транжиры” или “Премиальные клиенты”.

💰 Пример 3 — “Пользователь кредитного аванса”
test_client_3 = {
    "BALANCE": 3000,
    "BALANCE_FREQUENCY": 0.9,
    "PURCHASES": 1500,
    "ONEOFF_PURCHASES": 300,
    "INSTALLMENTS_PURCHASES": 1200,
    "CASH_ADVANCE": 5000,
    "PURCHASES_FREQUENCY": 0.4,
    "ONEOFF_PURCHASES_FREQUENCY": 0.1,
    "PURCHASES_INSTALLMENTS_FREQUENCY": 0.35,
    "CASH_ADVANCE_FREQUENCY": 0.8,
    "CASH_ADVANCE_TRX": 10,
    "PURCHASES_TRX": 20,
    "CREDIT_LIMIT": 4000,
    "PAYMENTS": 4500,
    "MINIMUM_PAYMENTS": 1000,
    "PRCFULL_PAYMENT": 0.2,
    "TENURE": 12
}


💡 Часто пользуется авансом, может попасть в сегмент “Клиенты с высокой кредитной нагрузкой”.