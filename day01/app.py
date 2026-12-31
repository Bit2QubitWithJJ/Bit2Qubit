"""Bit2Qubit • Inside TLS lesson 01. All network messages are illustrative."""
from time import monotonic

import streamlit as st
st.set_page_config(page_title="Bit2Qubit · Day 01", layout="centered")

s = st.session_state
s.setdefault("step", 0)
s.setdefault("playing", False)
s.setdefault("last", 0.0)
PRODUCTS = {"101": "Wireless headphones · £99", "102": "Bluetooth speaker · £45"}
END = 9


def jump(step):
    s.step = max(0, min(step, END))
    s.playing = False


def toggle():
    if s.step in (0, END):
        s.step = 1
    s.playing = not s.playing
    s.last = monotonic()


def journey(pid):
    item = PRODUCTS[pid]
    # Heading, network label, explanation, example data
    return [
        ("Choose a product to follow", "Ready",
         "Follow one page request. Use Next to move at your own pace or Play to run the whole journey.",
         "Will the DNS resolver see the product number?"),
        ("Read the URL", "Reading URL",
         "The browser separates the shop’s hostname from the path and query. HTTPS tells it to use a secure connection.",
         f"Hostname    www.example.com\nPath        /products\nQuery       id={pid}"),
        ("Ask DNS for an address", "DNS query →",
         "The browser needs an IP address. Only the hostname from the URL goes into this DNS lookup.",
         "Lookup: www.example.com"),
        ("Get the address back", "← DNS answer",
         "The DNS resolver returns an IP address. Routers use that address to forward packets towards the shop.",
         "www.example.com → 192.0.2.10 (example address)"),
        ("Open a TCP connection", "TCP handshake",
         "Your computer connects to the server on port 443, the default for HTTPS. They synchronise sequence numbers so TCP can deliver bytes in order.",
         "1. Client → Server    SYN\n2. Server → Client    SYN-ACK\n3. Client → Server    ACK"),
        ("Secure the connection", "TLS handshake",
         "The browser checks the server’s certificate, hostname and proof that it controls the matching private key. Both sides derive keys to protect their messages.",
         "1. Browser → Server   ClientHello\n2. Server → Browser   ServerHello\n3. Server → Browser   EncryptedExtensions\n4. Server → Browser   Certificate\n5. Server → Browser   CertificateVerify\n6. Server → Browser   Finished\n7. Browser → Server   Finished"),
        ("Ask for the product", "GET →",
         f"Now the browser asks for product {pid}. Here are the first two lines of the HTTP request before TLS encrypts it.",
         f"GET /products?id={pid} HTTP/1.1\nHost: www.example.com"),
        ("Process the request", "Processing…",
         "The server reads the request and prepares the product page.",
         f"Requested product: {pid}"),
        ("Return the answer", "← 200 OK",
         "The server sends the response back over the encrypted connection. Here’s a simplified view after the browser decrypts it.",
         f"HTTP/1.1 200 OK\nContent-Type: text/html\n\n<h1>{item}</h1>"),
        ("Display the page", "Page loaded",
         "The browser reads the HTML and draws the page. It may send additional requests for images, styles and scripts.",
         item),
    ]


def diagram(step, label):
    target = "DNS resolver" if step in (2, 3) else "Web server"
    direction = {2: "out", 3: "in", 4: "tcp", 5: "tls", 6: "out", 8: "in"}.get(step, "idle")
    st.html(f"""
    <style>
    .b2q {{background:#0b1b36;color:#fff;display:grid;grid-template-columns:24% 52% 24%;
      text-align:center;align-items:center;border-radius:16px;padding:24px 5px;font-size:clamp(12px,2vw,16px)}}
    .b2q svg {{display:block;margin:0 auto 7px;width:46px;stroke:#66eadb;fill:none;stroke-width:3}}
    .b2q strong {{color:#b8d6ff}} .b2q .track {{height:2px;background:#5878ad;position:relative;margin:14px 6px}}
    @keyframes travel{step} {{from{{left:0}}to{{left:calc(100% - 18px)}}}}
    .b2q i {{position:absolute;width:18px;height:12px;top:-5px;border-radius:4px;
      background:#4ef0d6;animation:travel{step} 1.6s ease-in-out both}}
    .b2q .in {{animation-direction:reverse;background:#ffcd73}}
    .b2q .tcp,.b2q .tls {{animation-duration:.9s;animation-iteration-count:3;animation-direction:alternate}}
    .b2q .tls {{animation-iteration-count:4;background:#c6abff}}
    .b2q .idle {{display:none}}
    @media(prefers-reduced-motion:reduce){{.b2q i{{animation:none;left:45%}}}}
    </style>
    <div class="b2q" role="img" aria-label="Browser, {label}, {target}">
    <div><svg viewBox="0 0 60 50"><rect x="3" y="4" width="54" height="35" rx="4"/>
    <path d="M3 14H57M30 39V46M19 46H41"/></svg>Browser</div>
    <div><strong>{label}</strong><div class="track"><i class="{direction}"></i></div></div>
    <div><svg viewBox="0 0 60 50"><rect x="5" y="4" width="50" height="18" rx="4"/>
    <rect x="5" y="28" width="50" height="18" rx="4"/><path d="M11 13h6m4 0h5M11 37h6m4 0h5"/></svg>{target}</div></div>
    """)


st.caption("BIT2QUBIT  /  INSIDE TLS   •   LESSON 01     ·     JIJO JOHN")
st.title("What happens when you type a URL into your browser?")
pid = st.radio("Product ID", list(PRODUCTS), horizontal=True, key="pid", on_change=jump, args=(0,))
st.code(f"https://www.example.com/products?id={pid}", language=None)
heading, label, text, example = journey(pid)[s.step]
diagram(s.step, label)
st.progress(s.step / END, text=f"Step {s.step} of {END}" if s.step else "Ready to start")
with st.container(horizontal=True):
    st.button("Start" if not s.step else ("Replay" if s.step == END else "Next →"),
              type="primary", on_click=jump, args=(1 if s.step == END else s.step + 1,), key="next")
    st.button("Pause" if s.playing else "Play", on_click=toggle, key="play")
    st.button("Back", disabled=not s.step, on_click=jump, args=(s.step - 1,), key="back")
    st.button("Reset", on_click=jump, args=(0,), key="reset")
st.subheader(heading)
st.write(text)
if s.step == 4:
    st.code(example, language=None, wrap_lines=True)
elif s.step == END:
    st.success(example)
    st.info("Try the other product. The DNS name stays the same. The product ID changes inside the encrypted HTTP request.")
elif not s.step:
    st.info(example)
else:
    st.code(example, language=None, wrap_lines=True)

with st.expander("What changes in a real browser?"):
    st.write("This model assumes a fresh HTTP/1.1 connection over TCP and a full TLS 1.3 handshake. A browser can use cached answers, reuse an existing connection or use HTTP/3 over QUIC. Moving blocks show the direction of communication, not exact packet counts or timings.")
st.caption("Illustration only. The simulator sends no requests to the example shop or DNS resolver.")

# Only schedule a clock while playing. Rerun the page on a step change.
@st.fragment(run_every=1 if s.playing else None)
def clock():
    if s.playing and monotonic() - s.last >= 6:
        s.last = monotonic()
        s.step = min(END, s.step + 1)
        if s.step == END:
            s.playing = False
        st.rerun()


clock()
