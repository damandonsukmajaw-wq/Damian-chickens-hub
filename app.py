import streamlit as st
import urllib.parse
from datetime import datetime
import json
import os
from dotenv import load_dotenv

load_dotenv()

# ---------------- CONFIG ----------------
PHONE = "918787557480"
STATUS_FILE = "status.json"
STOCK_FILE = "stock.json"

st.set_page_config(
    page_title="🐓 Damian Chickens Hub",
    page_icon="🔥",
    layout="centered"
)

# ---------------- PREMIUM FONT STYLE ----------------
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@700;900&display=swap');

.title{
    text-align:center;
    font-size:52px;
    font-weight:900;
    font-family:'Cinzel', serif;
    color:white;
    letter-spacing:2px;
    text-shadow:0px 0px 18px rgba(255,140,0,0.7);
    margin-bottom:5px;
}

.stApp{
    background:#0e1117;
    color:white;
    font-family:'Segoe UI';
}

/* HEADINGS */
h1,h2,h3,h4{
    color:white;
}

/* LABELS */
label{
    color:white !important;
    font-weight:600 !important;
}

/* INPUTS */
input, textarea{
    background:white !important;
    color:black !important;
    border-radius:10px !important;
}

/* SELECT BOX */
div[data-baseweb="select"]{
    background:white !important;
    color:black !important;
    border-radius:10px !important;
}

/* CARD */
.card{
    background:#1c1f26;
    padding:18px;
    border-radius:16px;
    margin-bottom:20px;
    border:1px solid #2d3139;
    box-shadow:0 0 12px rgba(0,0,0,0.3);
}

/* REVIEW */
.review{
    background:#1c1f26;
    padding:18px;
    border-radius:14px;
    margin-top:15px;
}

/* BUTTON */
.stButton > button{
    width:100%;
    height:3em;
    background:#25D366;
    color:white;
    border:none;
    border-radius:10px;
    font-size:16px;
    font-weight:bold;
}

/* PREMIUM STATUS */
.banner{
    background:linear-gradient(90deg,#ff6600,#ffcc00);
    padding:16px;
    border-radius:14px;
    text-align:center;
    color:black;
    font-weight:bold;
    font-size:18px;
    margin-bottom:15px;
    box-shadow:0 0 20px rgba(255,140,0,0.4);
}

.stock{
    color:#ff4d4d;
    font-weight:bold;
    font-size:15px;
}

.product-card{
    background:#1c1f26;
    padding:14px;
    border-radius:14px;
    border:1px solid #2d3139;
    margin-bottom:15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- CREATE STATUS FILE ----------------
if not os.path.exists(STATUS_FILE):

    default_status = {
        "status":
        "🔥 Fresh Flame Finished Chicken Available Today"
    }

    with open(STATUS_FILE, "w") as f:
        json.dump(default_status, f)

# ---------------- LOAD STATUS ----------------
with open(STATUS_FILE, "r") as f:
    data = json.load(f)

current_status = data["status"]

# ---------------- CREATE / LOAD STOCK FILE ----------------
default_stock = {

    "🔥 Dressed Kuroiler": 4,
    "🐓 Live Kuroiler": 7,
    "🫀 Kuroiler Liver": 5,

    "🔥 Flame Dressed Broiler": 10,
    "🫀 Broiler Liver": 5
}

# CREATE FILE IF NOT EXISTS
if not os.path.exists(STOCK_FILE):

    with open(STOCK_FILE, "w") as f:
        json.dump(default_stock, f)

# LOAD STOCK SAFELY
try:

    with open(STOCK_FILE, "r") as f:
        stock = json.load(f)

except:

    stock = default_stock

    with open(STOCK_FILE, "w") as f:
        json.dump(default_stock, f)

# ---------------- SESSION STORAGE ----------------
if "order_history" not in st.session_state:
    st.session_state.order_history = []

if "customers" not in st.session_state:
    st.session_state.customers = {}

# ---------------- HEADER ----------------
st.markdown(
    "<h1 style='text-align:center;'>🐓 Demian Chicken Hub</h1>",
    unsafe_allow_html=True
)

st.caption(
    "Premium Kuroiler • Flame Finished • Direct Farm Order"
)

# ---------------- LIVE STATUS ----------------
st.markdown(f"""
<div class='banner'>
{current_status}
</div>
""", unsafe_allow_html=True)

st.warning(
    "⚠️ Limited Daily Stock — First Come First Serve"
)
# ---------------- ADMIN PANEL ----------------
with st.expander("🔒 Admin Panel"):

    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

    password = st.text_input(
        "Enter Admin Password",
        type="password"
    )

    # LOGIN SUCCESS
    if password and password == ADMIN_PASSWORD:

        st.success("✅ Admin Access Granted")

        # ---------------- STATUS UPDATE ----------------
        new_status = st.text_area(
            "Update Today's Status",
            value=current_status
        )

        if st.button(
            "✅ Save Status",
            key="save_status_btn"
        ):

            updated = {
                "status": new_status
            }

            with open(STATUS_FILE, "w") as f:
                json.dump(updated, f)

            st.success(
                "✅ Status Updated Successfully"
            )

        st.divider()

        # ---------------- STOCK MANAGER ----------------
        st.subheader("📦 Live Stock Manager")

        updated_stock = {}

        for item_name in stock:

            updated_stock[item_name] = st.number_input(
                f"{item_name} Stock",
                min_value=0,
                value=int(stock[item_name]),
                step=1,
                key=f"stock_{item_name}"
            )

        if st.button(
            "💾 Save Stock",
            key="save_stock_btn"
        ):

            with open(STOCK_FILE, "w") as f:
                json.dump(updated_stock, f)

            stock = updated_stock

            st.success("✅ Stock Updated")

    elif password:

        st.error("❌ Wrong Password")

        # ---------------- BUSINESS DASHBOARD ----------------
        st.subheader("📊 Business Dashboard")

        total_orders = len(
            st.session_state.order_history
        )

        total_sales = sum(
            order["amount"]
            for order in st.session_state.order_history
        )

        repeat_customers = len(
            st.session_state.customers
        )

        st.info(f"📦 Orders: {total_orders}")
        st.info(f"💰 Total Sales: ₹{total_sales}")
        st.info(f"🔁 Repeat Customers: {repeat_customers}")

        st.divider()

        # ---------------- ORDER HISTORY ----------------
        st.subheader("📜 Order History")

        if st.session_state.order_history:

            for order in reversed(
                st.session_state.order_history
            ):

                st.markdown(f'''
                <div class="card">

                🆔 {order["id"]}<br><br>

                👤 {order["name"]}<br><br>

                📞 {order["phone"]}<br><br>

                💰 ₹{order["amount"]}<br><br>

                📅 {order["time"]}

                </div>
                ''', unsafe_allow_html=True)

        else:

            st.info("No Orders Yet")

    # ---------------- WRONG PASSWORD ----------------
    elif password != "":

        st.error("❌ Wrong Password")

        # ---------------- STATUS UPDATE ----------------
        new_status = st.text_area(
            "Update Today's Status",
            value=current_status
        )

        if st.button(
            "✅ Save Status",
            key="save_status_btn"
        ):

            updated = {
                "status": new_status
            }

            with open(STATUS_FILE, "w") as f:
                json.dump(updated, f)

            st.success(
                "✅ Status Updated Successfully"
            )

        st.divider()

        # ---------------- STOCK MANAGER ----------------
        st.subheader("📦 Live Stock Manager")

        updated_stock = {}

        for item_name in stock:

            updated_stock[item_name] = st.number_input(
                f"{item_name} Stock",
                min_value=0.0,
                value=float(stock[item_name]),
                step=0.25,
                key=f"stock_{item_name}"
            )

        if st.button(
            "💾 Save Stock",
            key="save_stock_btn"
        ):

            with open(STOCK_FILE, "w") as f:
                json.dump(updated_stock, f)

            stock = updated_stock

            st.success("✅ Stock Updated")

        st.divider()

        # ---------------- DASHBOARD ----------------
        st.subheader("📊 Business Dashboard")

        total_orders = len(
            st.session_state.order_history
        )

        total_sales = sum(
            order["amount"]
            for order in st.session_state.order_history
        )

        repeat_customers = len(
            st.session_state.customers
        )

        st.info(f"📦 Orders: {total_orders}")
        st.info(f"💰 Total Sales: ₹{total_sales}")
        st.info(f"🔁 Repeat Customers: {repeat_customers}")

        st.divider()

        # ---------------- ORDER HISTORY ----------------
        st.subheader("📜 Order History")

        if st.session_state.order_history:

            for order in reversed(
                st.session_state.order_history
            ):

                st.markdown(f"""
                <div class='card'>

                🆔 {order['id']}<br><br>

                👤 {order['name']}<br><br>

                📞 {order['phone']}<br><br>

                💰 ₹{order['amount']}<br><br>

                📅 {order['time']}

                </div>
                """, unsafe_allow_html=True)

        else:
            st.info("No Orders Yet")

    elif password != "":
        st.error("❌ Wrong Password")

st.divider()

# ---------------- TRUST SECTION ----------------
st.markdown("""
<div class='card'>

<h3>✅ Why Customers Choose Us</h3>

🐓 Farm Raised Chicken<br><br>
🔥 Flame Finished Cleaning<br><br>
🧼 Fresh Same-Day Cutting<br><br>
⚡ Fast Service<br><br>
💯 Direct From Farm

</div>
""", unsafe_allow_html=True)

st.divider()

# ---------------- SMART CALCULATOR ----------------
st.subheader("🤖 Chicken Requirement Calculator")

people = st.number_input(
    "👥 Number of People",
    min_value=0,
    step=1
)

def calculate_meat(p):

    if p <= 0:
        return 0,0,0

    avg = round(p / 6, 2)
    light = round(p / 7, 2)
    heavy = round(p / 5, 2)

    return avg, light, heavy

avg, light, heavy = calculate_meat(people)

if people > 0:

    st.markdown(f"""
    <div class="card">

    <h4>🍗 Meat Estimation</h4>

    👥 People: <b>{people}</b><br><br>

    🌿 Light Eaters: <b>{light} kg</b><br>
    🔥 Average: <b>{avg} kg</b><br>
    🍖 Heavy Eaters: <b>{heavy} kg</b>

    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------- CHICKEN TYPE ----------------
st.subheader("🐔 Select Chicken Type")

if "selected" not in st.session_state:
    st.session_state["selected"] = ""

col1, col2 = st.columns(2, gap="small")

# -------- KUROILER --------
with col1:

    st.image(
        "https://res.cloudinary.com/dob7ppnsr/image/upload/v1778673194/Kuroiler_Flame_sf3izm.jpg",
        use_container_width=True
    )

    if st.button(
        "🐓 Kuroiler",
        use_container_width=True,
        key="kuroiler_main_btn"
    ):

        st.session_state["selected"] = "Kuroiler"
        st.rerun()

# -------- BROILER --------
with col2:

    st.image(
        "https://res.cloudinary.com/dob7ppnsr/image/upload/v1778673207/broiler_flame_yjhzdy.jpg",
        use_container_width=True
    )

    if st.button(
        "🍗 Broiler",
        use_container_width=True,
        key="broiler_main_btn"
    ):

        st.session_state["selected"] = "Broiler"
        st.rerun()

selected = st.session_state["selected"]

qty = {}

# ---------------- PRODUCTS ----------------
if selected == "Kuroiler":

    st.success("🔥 Premium Kuroiler Selected")

    products = {

        "🔥 Dressed Kuroiler": {
            "price": 500,
            "img":
            "https://res.cloudinary.com/dob7ppnsr/image/upload/v1778673194/Kuroiler_Flame_sf3izm.jpg"
        },

        "🐓 Live Kuroiler": {
            "price": 350,
            "img":
            "https://res.cloudinary.com/dob7ppnsr/image/upload/v1773732853/Live_Kuroiler_sqmumk.png"
        },

        "🫀 Kuroiler Liver": {
            "price": 450,
            "img":
            "https://res.cloudinary.com/dob7ppnsr/image/upload/v1773732851/dohjem_acyhun.jpg"
        }

    }

elif selected == "Broiler":

    st.success("🍗 Fresh Broiler Selected")

    products = {

        "🔥 Flame Dressed Broiler": {
            "price": 360,
            "img":
            "https://res.cloudinary.com/dob7ppnsr/image/upload/v1778673207/broiler_flame_yjhzdy.jpg"
        },

        "🫀 Broiler Liver": {
            "price": 360,
            "img":
            "https://res.cloudinary.com/dob7ppnsr/image/upload/v1773732851/dohjem_acyhun.jpg"
        }

    }

else:

    products = {}

# ---------------- PRODUCT DISPLAY ----------------
if selected:

    product_cols = st.columns(2, gap="small")

    for index, item in enumerate(products):

        with product_cols[index % 2]:

            stock_text = ""

            if stock[item] <= 0:
                stock_text = "❌ SOLD OUT"

            elif stock[item] <= 5:
                stock_text = f"⚠️ Only {stock[item]} Left"

            st.markdown(f"""
            <div class="product-card">

            <h4>{item}</h4>

            ₹{products[item]['price']} / kg<br><br>

            <div class='stock'>
            {stock_text}
            </div>

            </div>
            """, unsafe_allow_html=True)

            st.image(
                products[item]["img"],
                use_container_width=True
            )

            if stock[item] <= 0:

                qty[item] = 0
                st.error("This Item Is Sold Out")

            else:

                qty[item] = st.number_input(
                    f"{item} Quantity (kg)",
                    min_value=0.0,
                    max_value=100.0,
                    value=0.0,
                    step=0.25,
                    key=f"qty_{item}"
                )

# ---------------- CUT PREFERENCE ----------------
st.divider()

st.subheader("✂️ Cutting Preference")

cut = st.selectbox(
    "Select Cut Type",
    [
        "Curry Cut",
        "Small Pieces",
        "Large Pieces",
        "Leg Pieces Priority",
        "Breast Pieces Priority",
        "Custom"
    ]
)

note = st.text_area(
    "📝 Extra Instructions"
)

# ---------------- CALCULATIONS ----------------
total_qty = sum(qty.values())

total_amount = sum(
    qty[item] * products[item]["price"]
    for item in products
)

final_total = total_amount

# ---------------- ORDER REVIEW ----------------
if total_qty > 0:

    st.divider()

    st.subheader("📊 Order Review")

    for item in qty:

        if qty[item] > 0:

            subtotal = (
                qty[item] *
                products[item]["price"]
            )

            st.write(
                f"{item}: {qty[item]} kg → ₹{subtotal}"
            )

    st.write("---")

    st.write(f"📦 Total Quantity: {total_qty} kg")
    st.write(f"💰 Final Total: ₹{final_total}")

    st.write("---")

    st.write(f"✂️ Cut Type: {cut}")

    if note:
        st.write(f"📝 Instructions: {note}")

    approx_people = round(total_qty * 6)

    st.info(
        f"👥 Serves approximately {approx_people} people"
    )

# ---------------- DELIVERY ESTIMATION ----------------
st.divider()

st.subheader("🚚 Estimated Delivery Time")

if total_qty > 0:

    if total_qty <= 2:
        st.success("⏱ Delivery: 30–45 Minutes")

    elif total_qty <= 5:
        st.success("⏱ Delivery: 45–60 Minutes")

    else:
        st.success("⏱ Delivery: 60–90 Minutes")

# ---------------- CUSTOMER DETAILS ----------------
st.divider()

st.subheader("🧾 Customer Information")

name = st.text_input(
    "Full Name"
)

phone = st.text_input(
    "Phone Number"
)

address = st.text_area(
    "Delivery Address"
)

# ---------------- PLACE ORDER ----------------
if st.button(
    "🚀 Place Order on WhatsApp",
    key="place_order_btn"
):

    if not name or not phone or not address:

        st.warning(
            "⚠️ Please fill all customer details"
        )

    elif total_qty == 0:

        st.warning(
            "⚠️ Please select at least one product"
        )

    else:

        order_id = (
            f"ORD{int(datetime.now().timestamp())}"
        )

        # ---------------- SAVE CUSTOMER ----------------
        st.session_state.customers[phone] = {
            "name": name,
            "last_order": str(datetime.now())
        }

        # ---------------- SAVE ORDER HISTORY ----------------
        st.session_state.order_history.append({
            "id": order_id,
            "name": name,
            "phone": phone,
            "amount": final_total,
            "time": str(datetime.now())
        })

        # ---------------- AUTO STOCK REDUCTION ----------------
        for item in qty:

            if qty[item] > 0:

                stock[item] = max(
                    0,
                    stock[item] - qty[item]
                )

        with open(STOCK_FILE, "w") as f:
            json.dump(stock, f)

        message = f"""
🔥 NEW ORDER

🆔 Order ID: {order_id}

👤 Name: {name}
📞 Phone: {phone}

------------------------

"""

        for item in qty:

            if qty[item] > 0:

                subtotal = (
                    qty[item] *
                    products[item]["price"]
                )

                message += (
                    f"{item}\n"
                    f"{qty[item]} kg × ₹{products[item]['price']} = ₹{subtotal}\n\n"
                )

        message += f"✂️ Cut Type: {cut}\n"

        if note:
            message += f"📝 Note: {note}\n"

        message += f"""

------------------------

📦 Total Quantity: {total_qty} kg

💰 Final Amount: ₹{final_total}

📍 Address:
{address}

"""

        whatsapp_url = (
            f"https://wa.me/{PHONE}?text="
            f"{urllib.parse.quote(message)}"
        )

        st.balloons()

        st.success(
            "✅ Order Ready — Tap Below To Send On WhatsApp"
        )

        st.markdown(f"""
<a href="{whatsapp_url}" target="_blank">
<button style="
background:#25D366;
color:white;
border:none;
padding:15px 25px;
border-radius:12px;
font-size:18px;
font-weight:bold;
cursor:pointer;
width:100%;
">
📲 Confirm Order On WhatsApp
</button>
</a>
""", unsafe_allow_html=True)