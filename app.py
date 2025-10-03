import streamlit as st
import pandas as pd

st.title("🛒 Online Retail - Product Pair Finder")

# Load precomputed rules
rules = pd.read_csv("rules_1.csv")

# Clean up antecedents and consequents (stored as strings from CSV)
rules['antecedents'] = rules['antecedents'].str.strip('{}').str.replace("'", "")
rules['consequents'] = rules['consequents'].str.strip('{}').str.replace("'", "")

# Sidebar product selector
all_products = sorted(list(rules['antecedents'].unique()))
selected_product = st.sidebar.selectbox("Select a product:", all_products)

# Filter rules where selected product is antecedent
filtered_rules = rules[rules['antecedents'] == selected_product]

if not filtered_rules.empty:
    st.write(f"### Customers who buy `{selected_product}` often also buy:")
    st.dataframe(filtered_rules[['antecedents','consequents','support','confidence','lift']])
else:
    st.warning(f"No strong rules found for `{selected_product}`")
