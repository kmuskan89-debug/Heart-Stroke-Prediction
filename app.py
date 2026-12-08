import streamlit as st
import pandas as pd
import joblib

model = joblib.load('svm_heart.pkl')
scaler = 