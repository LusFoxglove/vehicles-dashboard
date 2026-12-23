import pandas as pd
import streamlit as st
import plotly.express as px

# Cargar el conjunto de datos
df = pd.read_csv('vehicles_us.csv')

# Encabezado de la aplicación
st.title('Análisis de anuncios de vehículos')

st.write(
    'Esta aplicación permite explorar los anuncios de '
    'vehículos usados mediante visualizaciones interactivas.'
)

# Mostrar una muestra de los datos
st.subheader('Vista general del conjunto de datos')
st.dataframe(df.head())

# Crear histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Distribución del kilometraje de los vehículos')

    fig = px.histogram(
        df,
        x='odometer',
        title='Distribución del kilometraje'
    )

    st.plotly_chart(fig, use_container_width=True)

# Crear gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Relación entre kilometraje y precio')

    fig = px.scatter(
        df,
        x='odometer',
        y='price',
        title='Relación entre kilometraje y precio'
    )

    st.plotly_chart(fig, use_container_width=True)
