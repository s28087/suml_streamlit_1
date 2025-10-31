import streamlit as st
from transformers import pipeline
import pandas as pd
import time
import matplotlib as plt
import os
st.header('Przetwarzanie języka naturalnego')

option = st.selectbox(
    "Opcje",
    [
        "Wydźwięk emocjonalny tekstu (eng)",
        "tłumaczenie tekstu ang->niem",
    ],
)

if option == "Wydźwięk emocjonalny tekstu (eng)":
    text = st.text_area(label="Wpisz tekst")
    if text:
        classifier = pipeline("sentiment-analysis")
        answer = classifier(text)
        st.write(answer)

elif option == "tłumaczenie tekstu ang->niem":
    st.info("Wpisz tekst po angielsku aby przetłumaczyć go na język niemiecki.")
    text = st.text_area(label="Wpisz tekst do przetłumaczenia:")
    if text:
        with st.spinner("Tłumaczenie w toku......"):
            try:
                translator = pipeline("translation_en_to_de")
                translation = translator(text)
                st.success("tłumaczenie zakończone")
                st.image("https://tenor.com/pl/view/cat-kitty-cute-rolling-roll-gif-24153059.gif", width=100)
                st.balloons()
                st.write("wynik tłumaczenia:")
                st.write(translation[0]['translation_text'])
            except Exception as e:
                st.error(f"bład: {e}")

                st.caption("s28087")