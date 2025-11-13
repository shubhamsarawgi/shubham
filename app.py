import streamlit as st
stock = st.number_input("Stock (units)", min_value=0, step=1)
psubmit = st.form_submit_button("Create / Update product")
if psubmit:
if not pname:
st.error("Product name required")
else:
db.create_or_update_product(pname, price, desc, int(stock))
st.success(f"Product '{pname}' created/updated")


st.divider()
st.subheader("Products list")
products = db.get_all_products()
if products:
for p in products:
st.markdown(f"**{p['name']}** — ₹{p['price']:.2f} — Stock: {p.get('stock',0)}")
if p.get('description'):
st.caption(p['description'])
if st.button(f"Delete {p['name']}", key=f"del_{p['_id']}"):
db.delete_product_by_name(p['name'])
st.experimental_rerun()
else:
st.info("No products yet")


if st.button("Logout"):
for k in ["logged_in","user","is_admin","cart"]:
if k in st.session_state:
del st.session_state[k]
st.experimental_rerun()




def show_user_panel():
st.title("Tractor Store — Browse Tractors")
st.write(f"Hello **{st.session_state.user}**")


products = db.get_all_products()
if not products:
st.info("No products available. Please ask admin to add products.")
if st.button("Logout"):
for k in ["logged_in","user","is_admin","cart"]:
if k in st.session_state:
del st.session_state[k]
st.experimental_rerun()
return


cols = st.columns([3,1,1,1])
for p in products:
with st.container():
st.markdown(f"### {p['name']}")
st.write(p.get('description',''))
st.write(f"**Price:** ₹{p['price']:.2f} | **Stock:** {p.get('stock',0)}")
qty = st.number_input(f"Qty for {p['name']}", min_value=0, max_value=int(p.get('stock',0) or 0), key=f"q_{p['_id']}")
if st.button(f"Add to cart — {p['name']}", key=f"add_{p['_id']}"):
if qty <= 0:
st.warning("Choose quantity > 0")
else:
st.session_state.cart[p['name']] = {
"product_id": str(p['_id']),
"price": p['price'],
"qty": int(qty)
}
st.success(f"Added {qty} x {p['name']} to cart")


st.divider()
st.subheader("Cart")
if st.session_state.cart:
total = 0.0
for name, item in st.session_state.cart.items():
line = f"{item['qty']} x {name} @ ₹{item['price']:.2f} = ₹{item['qty']*item['price']:.2f}"
st.write(line)
total += item['qty']*item['price']
st.write(f"**Total: ₹{total:.2f}**")


if st.button("Buy now"):
show_user_panel()