import streamlit as st
import requests

API = "http://127.0.0.1:8000/api"
st.set_page_config(page_title="QuickBite", page_icon="🍽️")
st.title("🍽️ QuickBite Restaurant")
st.caption("Simple menu and order placement")

try:
    response = requests.get(f"{API}/menu/", timeout=3)
    response.raise_for_status()
    menu = response.json()
except requests.RequestException:
    st.error("Start the Django server first. See README.md.")
    st.stop()

available = [x for x in menu if x["available"]]
menu_tab, order_tab = st.tabs(["Menu", "Place Order"])

with menu_tab:
    st.subheader("Our Menu")
    if available:
        for item in available:
            st.write(f'**{item["name"]}**  ·  {item["category"]}  ·  ₹{item["price"]}')
    else:
        st.info("No menu items yet. Add items in Django admin.")

with order_tab:
    st.subheader("Place an Order")
    if not available:
        st.info("Add menu items in Django admin first.")
    else:
        with st.form("order_form"):
            customer = st.text_input("Customer name")
            table = st.number_input("Table number", min_value=1, value=1)
            selected = st.multiselect(
                "Select food items",
                options=[x["id"] for x in available],
                format_func=lambda item_id: next(x["name"] for x in available if x["id"] == item_id)
            )
            quantities = {}
            for item_id in selected:
                item = next(x for x in available if x["id"] == item_id)
                quantities[item_id] = st.number_input(
                    f'{item["name"]} quantity', min_value=1, value=1, key=f"qty_{item_id}"
                )
            submit = st.form_submit_button("Place Order")
            if submit:
                if not customer.strip() or not selected:
                    st.error("Enter customer name and select at least one item.")
                else:
                    payload = {
                        "customer_name": customer,
                        "table_number": int(table),
                        "items": [{"menu_item_id": i, "quantity": quantities[i]} for i in selected]
                    }
                    try:
                        result = requests.post(f"{API}/create-order/", json=payload, timeout=5)
                        if result.ok:
                            data = result.json()
                            st.success(f'Order placed! Order number: #{data["id"]}')
                            st.write(f'Total amount: ₹{float(data["total"]):.2f}')
                        else:
                            st.error(result.json().get("error", "Could not place order."))
                    except requests.RequestException:
                        st.error("Could not connect to Django.")
