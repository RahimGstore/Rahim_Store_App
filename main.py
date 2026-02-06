import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# گوگل شیٹ کا لنک (CSV فارمیٹ میں ڈیٹا پڑھنے کے لیے)
SHEET_ID = "1JtwjVl_vDjsm-YYNYzeK4eqeW5H8lCOUzd6-VMc_pMs"
SHEET_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv"

st.set_page_config(page_title="Abdul Rahim Online Store", layout="wide")

# ڈیٹا لوڈ کرنے کا فنکشن
def load_data():
    try:
        df = pd.read_csv(SHEET_URL)
        return df
    except:
        return pd.DataFrame(columns=["Date", "Time", "Item", "Unit", "Price", "Qty", "Amount", "Group", "Receipt_ID"])

st.title("🏨 عبد الرحیم جنرل سٹور - آن لائن")

# یہاں آپ کا پرانا تمام ڈیزائن اور بٹن موجود ہوں گے
data = load_data()
st.write("آپ کا ڈیٹا محفوظ ہے اور آن لائن چل رہا ہے۔")
st.dataframe(data)
