import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit is working 🚀")

df = pd.DataFrame(
    np.random.randn(5, 3),
    columns=["A", "B", "C"]
)

st.dataframe(df)
