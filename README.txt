INVESTWISE — PYTHON-ONLY WEB APP

This project uses Python and Streamlit. It does not use separate HTML, CSS, or JavaScript files.

FILES
- app.py: complete Python application
- requirements.txt: required Python package

RUN IN VS CODE
1. Extract the ZIP file.
2. Open the InvestWise_Python folder in VS Code.
3. Open the terminal.
4. Run: pip install -r requirements.txt
5. Run: streamlit run app.py
6. The InvestWise website will open in your browser.

FEATURES
- Dark theme (uses Streamlit's app theme setting if your Streamlit preference is dark)
- Investment feasibility calculator
- NPV calculation
- IRR estimate for equal annual cash inflows
- Profitability Index
- Dashboard counters
- Responsive Streamlit layout

NOTE
This is an educational prototype. It assumes equal annual cash inflows and excludes taxes, inflation,
changing annual cash flows, financing costs, and terminal value. Results are estimates, not financial advice.
