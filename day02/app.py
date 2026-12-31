import streamlit as st

st.set_page_config(page_title="Day 02 · The journey of a packet | Bit2Qubit", layout="centered")

st.caption("BIT2QUBIT   /   INSIDE TLS   •   DAY 02")
st.title("The journey of a packet")
st.write("Follow a request down the network stack on a laptop connected by Ethernet. Choose a layer to see what gets added.")
layers = [
    ("HTTP", "GET /products?id=101 HTTP/1.1", "The browser asks for a product page."),
    ("TLS", "TLS record containing encrypted HTTP data", "TLS protects the request and adds an authentication tag."),
    ("TCP", "TCP header | TLS bytes", "TCP adds ports and sequence information. One record can span several segments."),
    ("IP", "IP header | TCP segment", "The IP header carries the source and destination IP addresses."),
    ("Ethernet", "Frame header | IP packet | Frame check sequence", "The frame addresses the next hop on this link. Routers replace link-layer framing as the packet travels."),
]
choice = st.select_slider("Follow the bytes", [r[0] for r in layers], key="d2_layer")
_, example, note = next(row for row in layers if row[0] == choice)
st.code(example, language=None, wrap_lines=True)
st.write(note)
st.caption("Simplified teaching example. The request fits in one TCP segment here.")
answer = st.radio("Which header carries the destination port 443?", ["Ethernet", "IP", "TCP"], index=None, key="d2_quiz")
if answer == "TCP":
    st.success("Correct. TCP carries port numbers, while IP carries the destination address.")
elif answer:
    st.info("Look for the layer that distinguishes services on the same server.")
