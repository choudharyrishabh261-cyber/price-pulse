
import streamlit as st

st.set_page_config(
    page_title="Price Pulse",
    page_icon="📊",
    layout="wide"
)
st.sidebar.title("📊 Price Pulse")
st.sidebar.caption("Smart Pricing Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Pricing Calculator",
        "Competitor Analysis",
        "Business Insights"
    ]
)

st.sidebar.divider()
st.sidebar.success("Business Dashboard Active")
st.title("📊 Price Pulse")
st.subheader("Smart Pricing Intelligence for Small Businesses")

st.success("Welcome! Your Price Pulse app is running.")

st.write("Make smarter pricing decisions for your business.")

st.metric("Total Products", "40")
st.metric("Average Profit Margin", "25%")
st.metric("Potential Monthly Profit", "₹25,000")

import streamlit as st
import pandas as pd

import streamlit as st
import pandas as pd

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
}

[data-testid="stMetric"] {
    background: #172554;
    color: #ffffff;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #2563eb;
}

h1, h2, h3 {
    color: #38bdf8;
}

p, label {
    color: #e2e8f0;
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="Price Pulse",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Price Pulse")
st.subheader("Smart Pricing Intelligence for Small Businesses")

st.divider()

st.header("💰 Product Pricing Calculator")

col1, col2 = st.columns(2)

with col1:
    product = st.text_input("Product Name", "Coffee")
    cost = st.number_input("Cost Price (₹)", min_value=0.0, value=50.0)
    
with col2:
    selling = st.number_input("Selling Price (₹)", min_value=0.0, value=80.0)
    min_margin = st.slider("Minimum Profit Margin (%)", 0, 80, 20)

if selling > 0:
    profit = selling - cost
    margin = (profit / selling) * 100

    st.divider()
    st.header("📈 Pricing Analysis")

    c1, c2, c3 = st.columns(3)

    c1.metric("Cost Price", f"₹{cost:.2f}")
    c2.metric("Profit", f"₹{profit:.2f}")
    c3.metric("Profit Margin", f"{margin:.1f}%")

    safe_price = cost / (1 - min_margin / 100) if min_margin < 100 else 0

    if margin >= min_margin:
        st.success("✅ Your product meets the minimum profit margin!")
    else:
        st.warning("⚠️ Your profit margin is below your target.")

    st.info(f"💡 Recommended minimum selling price: ₹{safe_price:.2f}")

else:
    st.error("Selling price must be greater than zero.")

st.divider()

st.header("🏪 Competitor Price Comparison")

st.write("Compare your product price with competitor prices.")

my_price = st.number_input(
    "Your Product Price (₹)",
    min_value=1.0,
    value=80.0,
    key="my_price"
)

competitor1 = st.number_input(
    "Competitor 1 Price (₹)",
    min_value=1.0,
    value=90.0
)

competitor2 = st.number_input(
    "Competitor 2 Price (₹)",
    min_value=1.0,
    value=85.0
)

competitor3 = st.number_input(
    "Competitor 3 Price (₹)",
    min_value=1.0,
    value=95.0
)

comparison = pd.DataFrame({
    "Business": ["Your Business", "Competitor 1", "Competitor 2", "Competitor 3"],
    "Price": [my_price, competitor1, competitor2, competitor3]
})

st.bar_chart(
    comparison.set_index("Business")
)

average_competitor = (
    competitor1 + competitor2 + competitor3
) / 3

st.metric(
    "Average Competitor Price",
    f"₹{average_competitor:.2f}"
)

if my_price < average_competitor:
    st.success("You are priced below your competitors.")
elif my_price > average_competitor:
    st.warning("Your price is above the competitor average.")
else:
    st.info("Your price matches the competitor average.")

st.caption("Demo competitor prices are manually entered, not live market data.")

st.divider()

st.header("🤖 Smart Pricing Advisor")

st.write("Get an automatic pricing recommendation.")

if st.button("Generate Pricing Recommendation"):

    if margin < min_margin:
        st.warning(
            "Your profit margin is too low. Consider increasing your price."
        )
        st.write(f"Suggested price: ₹{safe_price:.2f}")

    elif my_price > average_competitor * 1.10:
        st.warning(
            "Your price is much higher than competitors. "
            "Consider reducing it."
        )

    elif my_price < average_competitor * 0.90:
        st.success(
            "Your price is competitive. "
            "You may have room to increase your price."
        )

    else:
        st.success(
            "Your pricing looks competitive. "
            "You can maintain your current price."
        )

st.caption("Recommendations are generated using transparent pricing rules.")

st.divider()

st.header("📂 Bulk Product Upload")

st.write("Upload your product data using a CSV file.")

uploaded_file = st.file_uploader(
    "Choose your CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        products = pd.read_csv(uploaded_file)

        required_columns = ["Product", "Cost", "Selling"]

        if all(col in products.columns for col in required_columns):

            products["Profit"] = products["Selling"] - products["Cost"]

            products["Margin"] = (
                products["Profit"] / products["Selling"].replace(0, float("nan"))
            ) * 100

            st.success("Products uploaded successfully!")

            st.dataframe(products, use_container_width=True)

            st.metric("Total Products", len(products))

            st.metric(
                "Total Potential Profit",
                f"₹{products['Profit'].sum():,.2f}"
            )

        else:
            st.error(
                "CSV must contain these columns: Product, Cost, Selling"
            )

    except Exception as e:
        st.error(f"Could not read CSV: {e}")

else:
    st.info("Upload a CSV file to analyze your products.")

st.divider()

st.header("📊 Business Profit Dashboard")

chart_data = pd.DataFrame({
    "Product": ["Coffee", "Tea", "Burger", "Pizza", "Sandwich"],
    "Profit": [30, 15, 40, 60, 30]
})

st.bar_chart(
    chart_data.set_index("Product")
)

st.subheader("💡 Business Insight")

best_product = chart_data.loc[
    chart_data["Profit"].idxmax()
]

st.success(
    f"{best_product['Product']} is your highest-profit product "
    f"with ₹{best_product['Profit']} profit."
)

