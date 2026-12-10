import streamlit as st
import pandas as pd
import joblib

model = joblib.load('model_rf.pkl')
kolom_model = joblib.load('kolom_model.pkl')

st.title('Estimasi Harga Kamar Hotel')
st.write('Masukkan karakteristik reservasi untuk mendapatkan estimasi harga rata-rata kamar per malam.')

col1, col2 = st.columns(2)
with col1:
    room_type = st.selectbox('Tipe Kamar', ['Room_Type 1', 'Room_Type 2', 'Room_Type 3', 'Room_Type 4',
                                            'Room_Type 5', 'Room_Type 6', 'Room_Type 7'])
    meal_plan = st.selectbox('Meal Plan', ['Meal Plan 1', 'Meal Plan 2', 'Meal Plan 3', 'Not Selected'])
    segmen = st.selectbox('Segmen Pasar', ['Online', 'Offline', 'Corporate', 'Aviation', 'Complementary'])
    dewasa = st.number_input('Jumlah Dewasa', min_value=0, max_value=4, value=2)
    anak = st.number_input('Jumlah Anak', min_value=0, max_value=10, value=0)
with col2:
    weekend = st.number_input('Malam Akhir Pekan', min_value=0, max_value=7, value=1)
    weekday = st.number_input('Malam Hari Kerja', min_value=0, max_value=17, value=2)
    lead_time = st.number_input('Lead Time (hari)', min_value=0, max_value=500, value=30)
    bulan = st.selectbox('Bulan Kedatangan', list(range(1, 13)))
    tahun = st.selectbox('Tahun Kedatangan', [2017, 2018])

if st.button('Estimasi Harga'):
    input_data = pd.DataFrame({
        'room_type_reserved': [room_type],
        'type_of_meal_plan': [meal_plan],
        'market_segment_type': [segmen],
        'no_of_adults': [dewasa],
        'no_of_children': [anak],
        'no_of_weekend_nights': [weekend],
        'no_of_week_nights': [weekday],
        'lead_time': [lead_time],
        'arrival_month': [bulan],
        'arrival_year': [tahun]
    })
    input_data = pd.get_dummies(input_data,
                                columns=['room_type_reserved', 'type_of_meal_plan', 'market_segment_type'],
                                dtype=int)
    input_data = input_data.reindex(columns=kolom_model, fill_value=0)

    hasil = model.predict(input_data)[0]
    st.success(f'Estimasi harga rata-rata kamar: {hasil:.2f} euro per malam')
