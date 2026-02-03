# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 22:27:52 2026

@author: mpilw
"""
import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Mpilwenhle Chakawa")

# Collect basic information
name = "Mpilwenhle Chakawa"
field = "Data Science"
institution = "University of Stellenbosch"

st.markdown("""
### About Me

I am a masters student at Stellenbosch University currently studying Industrial Engineering with a focus on Data Science. This page serves as a snapshot of my research profile. I am motivated by continuous learning and enjoy building accessible tools that make scientific data easier to understand and explore.
""")

st.header("Research Interests")
st.markdown("""
- **Recommender Systems** – Designing and evaluating intelligent systems that personalize content, products, or decisions using data-driven and machine learning techniques.

- **Smart Factory Manufacturing** – Applying data science and analytics to optimize manufacturing processes, improve efficiency, and support Industry 4.0 initiatives.

- **Digital Twins** – Developing virtual representations of physical systems to enable real-time monitoring, simulation, and predictive analysis.
""")

st.header("Skills & Tools")
st.markdown("""
**Programming & Data Science**
- Python (Pandas, NumPy, Scikit-learn)
- Data Visualization (Matplotlib, Seaborn, Streamlit)
- Exploratory Data Analysis (EDA)

**Engineering & Systems**
- Process Engineering
- Process Optimization
- Systems Modeling

**Tools & Platforms**
- Git & GitHub
- Jupyter Notebook
- Streamlit Cloud
""")


# Add a contact section
st.header("Contact Information")
email = "mpilwenhlenkala@gmail.com"
st.write(f"You can reach {name} at {email}.")