# 🛒 Online Retail - Product Pair Finder

This is a Streamlit app that shows association rules from the Online Retail II dataset.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Place your generated `rules_1.csv` file in the same folder.
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Deployment on Streamlit Cloud
1. Push all files (app.py, requirements.txt, rules_1.csv) to a GitHub repo.
2. Go to [Streamlit Cloud](https://share.streamlit.io/), connect the repo, and deploy.
3. Set `app.py` as the main entry file.

Users can then select a product from the sidebar and see which other products are often bought together.
