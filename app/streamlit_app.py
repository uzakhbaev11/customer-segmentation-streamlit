import streamlit as st
import joblib
import pandas as pd
import numpy as np



st.set_page_config(page_title='Bank Customer Segmentation', layout='centered')


@st.cache_resource
def load_model_and_scaler():
    model = joblib.load('./models/kmeans_model.joblib')
    scaler = joblib.load('./models/scaler.joblib')
    return model, scaler

kmeans_model, scaler = load_model_and_scaler()

st.title('Классификатор сегмента клиента банка')
st.write('Введите характеристики клиента — модель определит его сегмент.')


# Определение признаков
# Используем те же признаки, что и при обучении модели
FEATURES = [
'BALANCE', 'BALANCE_FREQUENCY', 'PURCHASES', 'ONEOFF_PURCHASES', 'INSTALLMENTS_PURCHASES',
'CASH_ADVANCE', 'PURCHASES_FREQUENCY', 'ONEOFF_PURCHASES_FREQUENCY', 'PURCHASES_INSTALLMENTS_FREQUENCY',
'CASH_ADVANCE_FREQUENCY', 'CASH_ADVANCE_TRX', 'PURCHASES_TRX', 'CREDIT_LIMIT', 'PAYMENTS', 'MINIMUM_PAYMENTS',
'PRC_FULL_PAYMENT', 'TENURE'
]


st.sidebar.header('Входные параметры клиента')
user_input = {}
for feat in FEATURES:
    # Используем number_input для числовых признаков
    user_input[feat] = st.sidebar.number_input(feat, value=0.0)


if st.button('Классифицировать'):
    X_new = pd.DataFrame([user_input], columns=FEATURES)
    # Обработка пропусков — использовать медиану или 0
    X_new = X_new.fillna(X_new.median())
    X_scaled = scaler.transform(X_new)
    cluster = int(kmeans_model.predict(X_scaled)[0])


    st.success(f'Клиент отнесён к сегменту: {cluster}')


    # Описание сегментов (пример)
    segment_descriptions = {
    0: {
    'name': 'Экономные клиенты',
    'desc': 'Низкие расходы, редкие транзакции, высокий остаток на счёте. Рекомендация: предложения по депозитам и сберегательным продуктам.'
    },
    1: {
    'name': 'Активные транжиры',
    'desc': 'Частые покупки, высокие траты. Рекомендация: кредитные карты с кешбэком и программы лояльности.'
    },
    2: {
    'name': 'Пользователи кредитного аванса',
    'desc': 'Частые снятия наличных в кредит. Рекомендация: кредитные лимиты, консультации по управлению долгом.'
    },
    3: {
    'name': 'Регулярные покупатели',
    'desc': 'Сбалансированные покупки и платежи. Рекомендация: рассмотреть перекрёстные продажи продуктов.'
    }
    }


    seg = segment_descriptions.get(cluster, {'name': 'Segment', 'desc': 'No description available'})
    st.subheader(seg['name'])
    st.write(seg['desc'])


    # Дополнительно: показать расстояния до центров кластеров
    distances = kmeans_model.transform(X_scaled)[0]
    dist_df = pd.DataFrame({'cluster': list(range(len(distances))), 'distance': distances})
    st.write('Расстояния до центров кластеров:')
    st.table(dist_df.sort_values('distance'))