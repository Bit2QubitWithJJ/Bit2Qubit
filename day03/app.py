import streamlit as st

st.set_page_config(page_title="Day 03 · HTTP and HTTPS | Bit2Qubit", layout="centered")

st.caption("BIT2QUBIT   /   INSIDE TLS   •   DAY 03")
st.title("Why did we move from HTTP to HTTPS?")
st.write("Switch protocols and compare what the browser sends with what a passive observer on the network can read.")
proto = st.radio("Protocol", ["HTTP", "HTTPS"], horizontal=True, key="d3_proto")
request = "GET /products?id=101 HTTP/1.1\nHost: www.example.com"
st.subheader("Inside the browser")
st.code(request, language=None)
st.subheader("On the network")
st.code(request if proto == "HTTP" else "TLS application data · encrypted", language=None)
st.write("The path and product number are readable." if proto == "HTTP" else "The path and product number are encrypted in transit. The destination IP and timing remain visible. The hostname may also be visible.")
st.caption("Illustration only. Both examples use HTTP/1.1. No network capture is performed.")
with st.expander("Can the shop still read the product ID?"):
    st.write("Yes. The shop receives the decrypted request. HTTPS also authenticates the server and protects data against changes in transit.")
