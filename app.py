import streamlit as st

#--------------------------------- SiDEBAR
st.sidebar.title("Moto Future - Aluguel de Motos")

Motos = ["Honda CG 160", "Honda biz125", "pop 110i", "NXR 160 Bros"]

Moto = st.sidebar.selectbox("Escolha sua Moto:", Motos)

#--------------------------------- BODY
st.title("Moto Future - Aluguel de Motos")
st.image(f"{Moto}.png")
st.write(f"Voce alugou a {Moto}")

dias = st.text_input(f"Quantos dias você ficou com a {Moto}?")
km = st.text_input(f"Quantos km você rodou com a {Moto}?")

if Moto == "Honda CG 160":
    diaria = 1000

elif Moto == "Honda biz125":
    diaria = 900

elif Moto == "pop 110i":
    diaria = 850

elif Moto == "NXR 160 Bros":
    diaria = 1200

if st.button("Calcular"):
    dias = int(dias)
    km = float(km)

    total = (diaria * dias) + (km * 0.15)

    st.warning(f"você alugou a {Moto} po {dias} dias e rodou {km} km. O total a pagar é R${total}.")
               