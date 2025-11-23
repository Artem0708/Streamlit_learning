import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(layout="wide")

st.sidebar.header('Настройки фильтров')

# 2. Добавляем слайдер.
# min_value=7 — минимум дней, max_value=90 — максимум, value=30 — по умолчанию
days = st.sidebar.slider('За какой период показать данные?', 7, 90, 30)

st.title('Ежедневный отчет KPI 📊')


# 1. Создаем переменные для трех вкладок
tab1, tab2, tab3 = st.tabs(["📈 Дашборд", "🔢 Данные", "🧮 Калькулятор"])

# Генерируем данные один раз, чтобы использовать их везде
df = pd.DataFrame(
    np.random.randn(days, 3),
    columns=['Выручка', 'Клиенты', 'Cost']
)


with tab1:
        
    st.header("Основные показатели")
    # Создаем 3 колонки для метрик
    col1, col2, col3 = st.columns(3)
    
    # Заполняем каждую колонку
    col1.metric(label="Выручка", value="$5,000", delta="12%")
    col2.metric(label="Новые клиенты", value="125", delta="-8%", delta_color="off")
    col3.metric(label="Cost", value="$40", delta="2.5%", delta_color="inverse")

    st.write(f'### Динамика показателей за последние {days} дней')

    # 2. Создаем интерактивный график
    # Plotly сам поймет, что колонки — это разные линии
    fig = px.line(df)
    st.plotly_chart(fig, use_container_width=True)
    
with tab2:
    st.header("Детальная таблица")
    # use_container_width=True растянет таблицу на всю ширину страницы
    st.dataframe(df, use_container_width=True)

with tab3:
    st.header("Калькулятор цены товара")
    # Создаем две колонки для ввода, чтобы было красиво
    c1, c2 = st.columns(2)

    # Поля ввода
    cost = c1.number_input("Себестоимость ($)", value=100.0, step=10.0)
    margin = c2.number_input("Наценка (%)", value=30.0, step=5.0)

    # Кнопка для запуска расчета
    if st.button("Рассчитать цену 🚀"):
        # Логика расчета
        sell_price = cost * (1 + margin / 100)
        profit = sell_price - cost
        
        st.success("Расчет выполнен успешно!")

        # Вывод результатов большими цифрами
        res_col1, res_col2 = st.columns(2)
        res_col1.metric("Цена продажи", f"${sell_price:.2f}")
        res_col2.metric("Прибыль с единицы", f"${profit:.2f}", delta=f"{margin}%")
