import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import time

# Page configuration
st.set_page_config(
    page_title="Mineral Trading Africa",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern design
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f4788;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2c5f9e;
        margin-top: 1rem;
        border-bottom: 2px solid #1f4788;
        padding-bottom: 0.5rem;
    }
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .status-approved {
        background-color: #10b981;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: bold;
    }
    .status-pending {
        background-color: #f59e0b;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: bold;
    }
    .status-review {
        background-color: #3b82f6;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: bold;
    }
    .mineral-card {
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        background-color: #f9fafb;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Home'

# Sample data
minerals_data = [
    {
        'id': 1,
        'mineral': 'Copper Cathode',
        'origin': 'DRC',
        'quantity': 500,
        'unit': 'MT',
        'incoterm': 'FOB',
        'price': 8500,
        'deposit_type': 'Escrow',
        'shipment_date': '2026-02-15',
        'status': 'Active',
        'lme_reference': 'Yes'
    },
    {
        'id': 2,
        'mineral': 'Copper Concentrate',
        'origin': 'Zambia',
        'quantity': 1000,
        'unit': 'MT',
        'incoterm': 'CIF',
        'price': 7200,
        'deposit_type': 'Block Fund',
        'shipment_date': '2026-03-01',
        'status': 'Bidding',
        'lme_reference': 'Yes'
    },
    {
        'id': 3,
        'mineral': 'Graphite',
        'origin': 'Tanzania',
        'quantity': 250,
        'unit': 'MT',
        'incoterm': 'FOB',
        'price': 1500,
        'deposit_type': 'Escrow',
        'shipment_date': '2026-02-20',
        'status': 'Active',
        'lme_reference': 'No'
    },
    {
        'id': 4,
        'mineral': 'Coltan',
        'origin': 'DRC',
        'quantity': 150,
        'unit': 'MT',
        'incoterm': 'CIF',
        'price': 45000,
        'deposit_type': 'Block Fund',
        'shipment_date': '2026-03-10',
        'status': 'Active',
        'lme_reference': 'No'
    }
]

# Navigation
def main():
    # Sidebar navigation
    with st.sidebar:
        st.image("https://via.placeholder.com/200x80/1f4788/ffffff?text=MTA+Logo", width=200)
        st.markdown("### Navigation")
        
        if not st.session_state.logged_in:
            pages = ['Home', 'About', 'Mineral Deals', 'Banking Support', 'Become a Member', 'Contact']
        else:
            if st.session_state.user_role == 'Buyer':
                pages = ['Dashboard', 'Browse Minerals', 'My Bids', 'Consulting', 'Profile']
            elif st.session_state.user_role == 'Seller':
                pages = ['Dashboard', 'My Listings', 'Post Mineral', 'Consulting', 'Profile']
            elif st.session_state.user_role == 'Admin':
                pages = ['Admin Dashboard', 'Verification', 'Deal Management', 'Bidding Control', 'Reports']
        
        for page in pages:
            if st.button(page, key=page, use_container_width=True):
                st.session_state.current_page = page
        
        st.markdown("---")
        if st.session_state.logged_in:
            st.markdown(f"**Logged in as:** {st.session_state.user_role}")
            if st.button("Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.user_role = None
                st.session_state.current_page = 'Home'
                st.rerun()
        else:
            if st.button("Login / Register", use_container_width=True):
                st.session_state.current_page = 'Login'
                st.rerun()
    
    # Main content routing
    if st.session_state.current_page == 'Home':
        home_page()
    elif st.session_state.current_page == 'About':
        about_page()
    elif st.session_state.current_page == 'Mineral Deals':
        mineral_deals_page()
    elif st.session_state.current_page == 'Banking Support':
        banking_page()
    elif st.session_state.current_page == 'Become a Member':
        membership_page()
    elif st.session_state.current_page == 'Contact':
        contact_page()
    elif st.session_state.current_page == 'Login':
        login_page()
    elif st.session_state.current_page == 'Dashboard':
        buyer_dashboard()
    elif st.session_state.current_page == 'Browse Minerals':
        browse_minerals_page()
    elif st.session_state.current_page == 'My Bids':
        my_bids_page()
    elif st.session_state.current_page == 'Consulting':
        consulting_page()
    elif st.session_state.current_page == 'My Listings':
        seller_listings_page()
    elif st.session_state.current_page == 'Post Mineral':
        post_mineral_page()
    elif st.session_state.current_page == 'Admin Dashboard':
        admin_dashboard()
    elif st.session_state.current_page == 'Verification':
        verification_page()
    elif st.session_state.current_page == 'Deal Management':
        deal_management_page()
    elif st.session_state.current_page == 'Bidding Control':
        bidding_control_page()
    elif st.session_state.current_page == 'Reports':
        reports_page()

# Pages
def home_page():
    st.markdown('<div class="main-header">🌍 Africa\'s Transparent Mineral Bidding & Trading Platform</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
            <div class="stat-card">
                <h2>150+</h2>
                <p>Verified Suppliers</p>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
            <div class="stat-card">
                <h2>$50M+</h2>
                <p>Trade Volume</p>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
            <div class="stat-card">
                <h2>15</h2>
                <p>African Countries</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### 🎯 Why Choose MTA?")
        st.markdown("""
        **Transparency:** All suppliers are verified with proper documentation and mining permits
        
        **Security:** Escrow and Block Fund payment protection for every transaction
        
        **Efficiency:** Digital platform replaces fragmented, slow deal execution
        
        **Competitive Pricing:** Bidding system ensures fair market discovery
        
        **Trust:** Banking support with SBLC, DLC, and MT760 instruments
        """)
    
    with col2:
        st.markdown("### 🚀 Get Started")
        st.info("Join Africa's premier mineral trading marketplace today")
        if st.button("Register Now", key="home_register", use_container_width=True):
            st.session_state.current_page = 'Become a Member'
            st.rerun()
    
    st.markdown("---")
    st.markdown("### 📊 Active Mineral Listings")
    
    df = pd.DataFrame(minerals_data)
    for _, mineral in df.head(4).iterrows():
        with st.expander(f"💎 {mineral['mineral']} - {mineral['origin']} ({mineral['quantity']} {mineral['unit']})"):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"**Price:** ${mineral['price']:,} per MT")
                st.write(f"**Incoterm:** {mineral['incoterm']}")
            with col2:
                st.write(f"**Deposit:** {mineral['deposit_type']}")
                st.write(f"**Shipment:** {mineral['shipment_date']}")
            with col3:
                st.write(f"**Status:** {mineral['status']}")
                st.write(f"**LME Reference:** {mineral['lme_reference']}")

def about_page():
    st.markdown('<div class="main-header">About Our Business</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ### The Problem We Solve
    
    African mineral trade faces critical challenges:
    - **Fragmented Markets:** Buyers struggle to find verified suppliers
    - **Fraud Risk:** Lack of transparency leads to scams and losses
    - **Slow Execution:** Manual processes delay deals by weeks or months
    - **Payment Insecurity:** No standardized escrow or protection mechanisms
    
    ### Our Solution
    
    MTA is a **buyer-centric digital platform** that brings transparency, speed, and security to mineral trading:
    
    ✅ **Verified Suppliers Only:** Comprehensive KYC and mining permit verification
    
    ✅ **Secure Payments:** Integrated escrow and block fund systems
    
    ✅ **Price Discovery:** Competitive bidding ensures fair market rates
    
    ✅ **Banking Support:** SBLC, DLC, MT760 instruments for large transactions
    
    ✅ **Human + Platform:** Expert consulting combined with digital efficiency
    
    ### Competitive Advantage
    
    Unlike platforms like Laprecio, B2BMineral, or MineralDex, we focus on:
    - **Africa-first** approach with local expertise
    - **End-to-end trust** through verification and escrow
    - **Hybrid model** combining technology with human expertise
    
    ### Our Vision
    
    To become Africa's #1 mineral trading marketplace, expanding from copper and coltan to all major minerals across the continent.
    """)
    
    st.markdown("---")
    st.markdown("### 🎯 Scalability Roadmap")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**Phase 1: Demo**\nProof of concept\n(Current)")
    with col2:
        st.success("**Phase 2: MVP**\nFull platform launch\n4 countries")
    with col3:
        st.warning("**Phase 3: Scale**\nAfrica-wide expansion\n15+ countries")

def mineral_deals_page():
    st.markdown('<div class="main-header">Mineral Deals & Ready Stock</div>', unsafe_allow_html=True)
    
    st.markdown("### 💎 Available Minerals")
    
    # Filters
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        filter_mineral = st.selectbox("Mineral Type", ["All", "Copper Cathode", "Copper Concentrate", "Graphite", "Coltan"])
    with col2:
        filter_origin = st.selectbox("Origin", ["All", "DRC", "Zambia", "Tanzania"])
    with col3:
        filter_status = st.selectbox("Status", ["All", "Active", "Bidding"])
    with col4:
        filter_deposit = st.selectbox("Deposit Type", ["All", "Escrow", "Block Fund"])
    
    # Display minerals
    df = pd.DataFrame(minerals_data)
    
    st.markdown("---")
    
    for _, mineral in df.iterrows():
        st.markdown(f"""
        <div class="mineral-card">
            <h3>💎 {mineral['mineral']}</h3>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.write(f"**Origin:** {mineral['origin']}")
            st.write(f"**Quantity:** {mineral['quantity']} {mineral['unit']}")
        with col2:
            st.write(f"**Price:** ${mineral['price']:,} per MT")
            st.write(f"**Incoterm:** {mineral['incoterm']}")
        with col3:
            st.write(f"**Deposit:** {mineral['deposit_type']}")
            st.write(f"**Shipment:** {mineral['shipment_date']}")
        with col4:
            status_class = "status-approved" if mineral['status'] == 'Active' else "status-pending"
            st.markdown(f'<span class="{status_class}">{mineral["status"]}</span>', unsafe_allow_html=True)
            st.write(f"**LME Ref:** {mineral['lme_reference']}")
            
            if mineral['status'] == 'Bidding':
                if st.button(f"Place Bid", key=f"bid_{mineral['id']}"):
                    st.info("Please login as a Buyer to place bids")
            else:
                if st.button(f"View Details", key=f"view_{mineral['id']}"):
                    st.success(f"Contact seller for {mineral['mineral']} deal")

def banking_page():
    st.markdown('<div class="main-header">Banking Support & Risk Management</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ### 🏦 Secure Payment Solutions
    
    MTA partners with leading African banks to provide world-class payment security for mineral transactions.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💰 Escrow Payments")
        st.info("""
        **How it works:**
        1. Buyer deposits funds into escrow account
        2. Seller ships minerals as per contract
        3. Buyer inspects and confirms quality
        4. Funds released to seller upon confirmation
        
        **Benefits:**
        - Protects both parties
        - Reduces fraud risk
        - Ensures contract compliance
        """)
        
        st.markdown("### 🔒 Block Fund")
        st.success("""
        **How it works:**
        1. Buyer's bank blocks funds in their account
        2. Proof of funds (POF) shared with seller
        3. Seller ships with payment guarantee
        4. Payment released upon delivery
        
        **Benefits:**
        - No upfront payment required
        - Bank guarantee for seller
        - Maintains buyer's cash flow
        """)
    
    with col2:
        st.markdown("### 📜 Banking Instruments")
        st.warning("""
        **SBLC - Standby Letter of Credit**
        - Bank guarantee for large transactions
        - $1M+ deals
        
        **DLC - Documentary Letter of Credit**
        - Document-based payment
        - International shipments
        
        **MT760 - SWIFT Message**
        - Bank-to-bank guarantee
        - Highest security level
        """)
        
        st.markdown("### 📊 Payment Flow Diagram")
        st.image("https://via.placeholder.com/500x300/2c5f9e/ffffff?text=Payment+Flow+Diagram", width=500)
    
    st.markdown("---")
    st.markdown("### ✅ Why Our Banking System Works")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.success("**Trust**\nBank-level security for every transaction")
    with col2:
        st.success("**Speed**\nAutomated release when conditions are met")
    with col3:
        st.success("**Compliance**\nFull regulatory adherence")

def membership_page():
    st.markdown('<div class="main-header">Become a Member</div>', unsafe_allow_html=True)
    
    st.markdown("### Choose Your Account Type")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🛒 Buyer Account")
        st.info("""
        **Perfect for:**
        - Mining companies
        - Trading houses
        - Manufacturers
        - Industrial buyers
        
        **You get access to:**
        - Verified supplier network
        - Bidding system
        - Escrow protection
        - Banking support
        - One-on-one consulting
        """)
        if st.button("Register as Buyer", use_container_width=True):
            st.session_state.registration_type = 'Buyer'
            show_registration_form('Buyer')
    
    with col2:
        st.markdown("### 💎 Seller Account")
        st.success("""
        **Perfect for:**
        - Mining companies
        - Mineral suppliers
        - Export companies
        - Licensed traders
        
        **You get access to:**
        - Global buyer network
        - Listing platform
        - Payment protection
        - Verification badge
        - Deal management tools
        """)
        if st.button("Register as Seller", use_container_width=True):
            st.session_state.registration_type = 'Seller'
            show_registration_form('Seller')

def show_registration_form(account_type):
    st.markdown(f"---")
    st.markdown(f"### 📝 {account_type} Registration Form")
    
    with st.form(f"{account_type}_registration"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.text_input("Company Name *")
            st.text_input("Contact Person *")
            st.text_input("Email Address *")
            st.text_input("Phone Number *")
        
        with col2:
            st.selectbox("Country *", ["DRC", "Zambia", "Tanzania", "Kenya", "South Africa", "Other"])
            st.text_input("City *")
            st.text_input("Address *")
            st.text_input("Tax ID / Registration Number *")
        
        st.markdown("### 📄 Required Documents")
        
        col1, col2 = st.columns(2)
        with col1:
            st.file_uploader("Business License *", type=['pdf', 'jpg', 'png'])
            st.file_uploader("Company Certificate *", type=['pdf', 'jpg', 'png'])
        
        with col2:
            if account_type == 'Seller':
                st.file_uploader("Mining Permit *", type=['pdf', 'jpg', 'png'])
            st.file_uploader("ID of Director *", type=['pdf', 'jpg', 'png'])
        
        st.checkbox("I agree to Terms & Conditions")
        st.checkbox("I agree to verification process")
        
        submitted = st.form_submit_button("Submit Application", use_container_width=True)
        
        if submitted:
            with st.spinner("Submitting application..."):
                time.sleep(2)
            st.success(f"✅ Application submitted successfully!")
            st.info("""
            **What happens next:**
            1. Document verification (2-3 business days)
            2. Background check
            3. Account approval notification
            4. Access granted to platform
            
            You will receive email updates at each stage.
            """)

def contact_page():
    st.markdown('<div class="main-header">Contact Us</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📧 Send Us a Message")
        
        with st.form("contact_form"):
            st.text_input("Your Name")
            st.text_input("Email Address")
            st.text_input("Subject")
            st.text_area("Message", height=150)
            
            if st.form_submit_button("Send Message", use_container_width=True):
                st.success("✅ Message sent! We'll respond within 24 hours.")
    
    with col2:
        st.markdown("### 📍 Contact Information")
        st.info("""
        **Email:**
        info@mta-platform.com
        
        **Phone:**
        +243 XXX XXX XXX
        
        **Address:**
        Kinshasa, DRC
        
        **Business Hours:**
        Mon-Fri: 8AM - 6PM WAT
        """)
        
        st.markdown("### 🌐 Follow Us")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.button("LinkedIn")
        with col2:
            st.button("Twitter")
        with col3:
            st.button("Facebook")

def login_page():
    st.markdown('<div class="main-header">Login to Your Account</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### 🔐 Demo Login")
        st.info("Use these demo credentials to explore the platform:")
        
        role = st.selectbox("Select User Role", ["Buyer", "Seller", "Admin"])
        
        st.text_input("Email", value=f"{role.lower()}@demo.com", disabled=True)
        st.text_input("Password", value="demo123", type="password", disabled=True)
        
        if st.button("Login", use_container_width=True):
            st.session_state.logged_in = True
            st.session_state.user_role = role
            st.session_state.current_page = 'Dashboard' if role != 'Admin' else 'Admin Dashboard'
            st.success(f"✅ Logged in as {role}")
            time.sleep(1)
            st.rerun()
        
        st.markdown("---")
        st.markdown("Don't have an account?")
        if st.button("Register Now", use_container_width=True):
            st.session_state.current_page = 'Become a Member'
            st.rerun()

def buyer_dashboard():
    st.markdown('<div class="main-header">Buyer Dashboard</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Active Bids", "3", "+1")
    with col2:
        st.metric("Won Deals", "12", "+2")
    with col3:
        st.metric("Total Spent", "$1.2M", "+$150K")
    with col4:
        st.metric("Saved", "$85K", "15%")
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📊 Recent Activity")
        
        activities = [
            {"action": "Bid Placed", "mineral": "Copper Cathode", "amount": "$8,200/MT", "status": "Pending"},
            {"action": "Deal Won", "mineral": "Graphite", "amount": "$1,450/MT", "status": "Processing"},
            {"action": "Payment Released", "mineral": "Coltan", "amount": "$44,500/MT", "status": "Completed"},
        ]
        
        for activity in activities:
            with st.expander(f"{activity['action']} - {activity['mineral']}"):
                st.write(f"**Amount:** {activity['amount']}")
                st.write(f"**Status:** {activity['status']}")
    
    with col2:
        st.markdown("### 🎯 Quick Actions")
        if st.button("Browse Minerals", use_container_width=True):
            st.session_state.current_page = 'Browse Minerals'
            st.rerun()
        if st.button("My Active Bids", use_container_width=True):
            st.session_state.current_page = 'My Bids'
            st.rerun()
        if st.button("Request Consulting", use_container_width=True):
            st.session_state.current_page = 'Consulting'
            st.rerun()

def browse_minerals_page():
    st.markdown('<div class="main-header">Browse Available Minerals</div>', unsafe_allow_html=True)
    
    df = pd.DataFrame(minerals_data)
    
    for _, mineral in df.iterrows():
        with st.container():
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                st.markdown(f"### 💎 {mineral['mineral']}")
                st.write(f"**Origin:** {mineral['origin']} | **Quantity:** {mineral['quantity']} MT")
                st.write(f"**Price:** ${mineral['price']:,}/MT | **Incoterm:** {mineral['incoterm']}")
            
            with col2:
                st.write(f"**Deposit:** {mineral['deposit_type']}")
                st.write(f"**Shipment:** {mineral['shipment_date']}")
            
            with col3:
                if mineral['status'] == 'Bidding':
                    if st.button(f"Place Bid", key=f"place_bid_{mineral['id']}", use_container_width=True):
                        show_bidding_form(mineral)
                else:
                    if st.button(f"Buy Now", key=f"buy_{mineral['id']}", use_container_width=True):
                        st.success(f"Purchase initiated for {mineral['mineral']}")
        
        st.markdown("---")

def show_bidding_form(mineral):
    st.markdown(f"### 🎯 Place Bid for {mineral['mineral']}")
    
    with st.form(f"bid_form_{mineral['id']}"):
        col1, col2 = st.columns(2)
        
        with col1:
            bid_quantity = st.number_input("Quantity (MT)", min_value=1, max_value=mineral['quantity'], value=mineral['quantity']//2)
            bid_price = st.number_input(f"Bid Price (per MT)", min_value=100, value=mineral['price']-100)
        
        with col2:
            bid_incoterm = st.selectbox("Incoterm", ["FOB", "CIF", "CFR"])
            delivery_date = st.date_input("Preferred Delivery")
        
        st.text_area("Additional Terms")
        
        if st.form_submit_button("Submit Bid", use_container_width=True):
            st.success(f"✅ Bid submitted: ${bid_price:,}/MT for {bid_quantity} MT")
            st.info("Bidding ends in 48 hours. You'll be notified if you win.")

def my_bids_page():
    st.markdown('<div class="main-header">My Bids</div>', unsafe_allow_html=True)
    
    st.markdown("### 🎯 Active Bids")
    
    bids = [
        {"mineral": "Copper Cathode", "quantity": 250, "bid": 8200, "current_high": 8350, "ends": "12:30:45", "status": "Outbid"},
        {"mineral": "Copper Concentrate", "quantity": 500, "bid": 7100, "current_high": 7100, "ends": "23:15:20", "status": "Winning"},
        {"mineral": "Graphite", "quantity": 100, "bid": 1480, "current_high": 1500, "ends": "05:45:10", "status": "Outbid"},
    ]
    
    for bid in bids:
        col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
        
        with col1:
            st.write(f"**{bid['mineral']}** - {bid['quantity']} MT")
        with col2:
            st.write(f"Your bid: ${bid['bid']:,}")
            st.write(f"Current: ${bid['current_high']:,}")
        with col3:
            st.write(f"⏱️ {bid['ends']}")
        with col4:
            if bid['status'] == 'Winning':
                st.success(bid['status'])
            else:
                st.error(bid['status'])
                if st.button("Increase", key=f"increase_{bid['mineral']}"):
                    st.info("Bid increased!")

def consulting_page():
    st.markdown('<div class="main-header">One-on-One Consulting</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ### 🤝 Expert Mineral Trading Consulting
    
    Need personalized support finding the right supplier or buyer? Our team of mineral trading experts can help.
    """)
    
    tab1, tab2 = st.tabs(["Submit Request", "My Requests"])
    
    with tab1:
        if st.session_state.user_role == 'Buyer':
            st.markdown("### 📋 Buyer Demand Form")
            
            with st.form("buyer_consulting"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.selectbox("Mineral Type", ["Copper Cathode", "Copper Concentrate", "Graphite", "Coltan", "Other"])
                    st.number_input("Quantity Needed (MT)", min_value=1)
                    st.selectbox("Incoterm Preference", ["FOB", "CIF", "CFR"])
                
                with col2:
                    st.multiselect("Preferred Origins", ["DRC", "Zambia", "Tanzania", "Kenya", "Other"])
                    st.date_input("Target Delivery Date")
                    st.number_input("Budget per MT ($)", min_value=100)
                
                st.text_area("Additional Requirements", height=100)
                
                if st.form_submit_button("Submit Request", use_container_width=True):
                    st.success("✅ Consulting request submitted! Our team will match you with suitable suppliers within 48 hours.")
        
        else:  # Seller
            st.markdown("### 📋 Seller Supply Form")
            
            with st.form("seller_consulting"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.selectbox("Mineral Type", ["Copper Cathode", "Copper Concentrate", "Graphite", "Coltan", "Other"])
                    st.number_input("Available Quantity (MT)", min_value=1)
                    st.selectbox("Origin", ["DRC", "Zambia", "Tanzania", "Kenya", "Other"])
                
                with col2:
                    st.selectbox("Incoterm", ["FOB", "CIF", "CFR"])
                    st.date_input("Available From")
                    st.number_input("Price per MT ($)", min_value=100)
                
                st.text_area("Product Specifications", height=100)
                
                if st.form_submit_button("Submit Supply", use_container_width=True):
                    st.success("✅ Supply listed! Our team will match you with potential buyers.")
    
    with tab2:
        st.markdown("### 📊 Consulting Request Status")
        
        requests = [
            {"id": "CR-001", "mineral": "Copper Cathode", "quantity": 500, "status": "Matched", "date": "2026-01-05"},
            {"id": "CR-002", "mineral": "Graphite", "quantity": 200, "status": "In Progress", "date": "2026-01-06"},
            {"id": "CR-003", "mineral": "Coltan", "quantity": 150, "status": "Submitted", "date": "2026-01-07"},
        ]
        
        for req in requests:
            with st.expander(f"{req['id']} - {req['mineral']} ({req['quantity']} MT)"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Status:** {req['status']}")
                    st.write(f"**Submitted:** {req['date']}")
                with col2:
                    if req['status'] == 'Matched':
                        st.success("Match found! Check your email for details.")
                    elif req['status'] == 'In Progress':
                        st.info("Our team is working on finding matches.")
                    else:
                        st.warning("Request under review.")

def seller_listings_page():
    st.markdown('<div class="main-header">My Mineral Listings</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Active Listings", "5")
    with col2:
        st.metric("Total Views", "127")
    with col3:
        st.metric("Bids Received", "23")
    with col4:
        st.metric("Deals Closed", "8")
    
    st.markdown("---")
    st.markdown("### 📦 Your Active Listings")
    
    df = pd.DataFrame(minerals_data[:2])
    
    for _, mineral in df.iterrows():
        with st.container():
            col1, col2, col3 = st.columns([2, 1, 1])
            
            with col1:
                st.markdown(f"### 💎 {mineral['mineral']}")
                st.write(f"**Quantity:** {mineral['quantity']} MT | **Price:** ${mineral['price']:,}/MT")
            
            with col2:
                st.write(f"**Views:** {mineral['id'] * 23}")
                st.write(f"**Bids:** {mineral['id'] * 5}")
            
            with col3:
                st.markdown(f'<span class="status-approved">{mineral["status"]}</span>', unsafe_allow_html=True)
                if st.button("Edit", key=f"edit_{mineral['id']}", use_container_width=True):
                    st.info(f"Edit listing {mineral['id']}")
        
        st.markdown("---")

def post_mineral_page():
    st.markdown('<div class="main-header">Post New Mineral Listing</div>', unsafe_allow_html=True)
    
    with st.form("post_mineral"):
        st.markdown("### 📝 Mineral Details")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.selectbox("Mineral Type *", ["Copper Cathode", "Copper Concentrate", "Graphite", "Coltan", "Other"])
            st.selectbox("Origin *", ["DRC", "Zambia", "Tanzania", "Kenya", "Other"])
            st.number_input("Quantity (MT) *", min_value=1)
            st.number_input("Price per MT ($) *", min_value=100)
        
        with col2:
            st.selectbox("Incoterm *", ["FOB", "CIF", "CFR"])
            st.selectbox("Deposit Type *", ["Escrow", "Block Fund", "Both"])
            st.date_input("Available From *")
            st.date_input("Shipment Date *")
        
        st.markdown("### 📋 Product Specifications")
        st.text_area("Detailed Description", height=100)
        
        col1, col2 = st.columns(2)
        with col1:
            st.number_input("Purity (%)", min_value=0.0, max_value=100.0, value=99.9)
            st.text_input("Grade/Quality")
        with col2:
            st.selectbox("Packaging", ["Bulk", "Bags", "Containers", "Other"])
            st.checkbox("LME Price Reference Available")
        
        st.markdown("### 📄 Supporting Documents")
        st.file_uploader("Assay Report", type=['pdf'])
        st.file_uploader("Export License", type=['pdf'])
        st.file_uploader("Product Images", type=['jpg', 'png'], accept_multiple_files=True)
        
        if st.form_submit_button("Publish Listing", use_container_width=True):
            with st.spinner("Publishing listing..."):
                time.sleep(2)
            st.success("✅ Mineral listing published successfully!")
            st.balloons()

def admin_dashboard():
    st.markdown('<div class="main-header">Admin Dashboard</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Pending Verifications", "7", "+2")
    with col2:
        st.metric("Active Deals", "24", "+5")
    with col3:
        st.metric("Active Bidding", "8", "-1")
    with col4:
        st.metric("Total Users", "156", "+12")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Platform Analytics")
        
        # Mock chart data
        chart_data = pd.DataFrame({
            'Date': pd.date_range('2026-01-01', periods=7),
            'Deals': [5, 8, 6, 12, 9, 15, 11],
            'New Users': [3, 5, 2, 8, 4, 6, 7]
        })
        
        st.line_chart(chart_data.set_index('Date'))
    
    with col2:
        st.markdown("### 🌍 Minerals by Country")
        
        country_data = pd.DataFrame({
            'Country': ['DRC', 'Zambia', 'Tanzania', 'Kenya'],
            'Listings': [45, 32, 18, 12]
        })
        
        st.bar_chart(country_data.set_index('Country'))
    
    st.markdown("---")
    st.markdown("### ⚡ Quick Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("Verify Suppliers", use_container_width=True):
            st.session_state.current_page = 'Verification'
            st.rerun()
    with col2:
        if st.button("Manage Deals", use_container_width=True):
            st.session_state.current_page = 'Deal Management'
            st.rerun()
    with col3:
        if st.button("Control Bidding", use_container_width=True):
            st.session_state.current_page = 'Bidding Control'
            st.rerun()
    with col4:
        if st.button("Generate Reports", use_container_width=True):
            st.session_state.current_page = 'Reports'
            st.rerun()

def verification_page():
    st.markdown('<div class="main-header">Supplier Verification Management</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Pending", "Under Review", "Approved"])
    
    with tab1:
        st.markdown("### ⏳ Pending Verification")
        
        pending = [
            {"id": "V-001", "company": "ABC Mining Ltd", "type": "Seller", "country": "DRC", "date": "2026-01-07"},
            {"id": "V-002", "company": "Global Traders Inc", "type": "Buyer", "country": "Zambia", "date": "2026-01-07"},
            {"id": "V-003", "company": "Export Minerals Co", "type": "Seller", "country": "Tanzania", "date": "2026-01-06"},
        ]
        
        for item in pending:
            with st.expander(f"{item['id']} - {item['company']} ({item['type']})"):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.write(f"**Country:** {item['country']}")
                    st.write(f"**Submitted:** {item['date']}")
                    st.write(f"**Documents:** Business License ✅, Mining Permit ✅, ID ✅")
                
                with col2:
                    if st.button("Start Review", key=f"review_{item['id']}", use_container_width=True):
                        st.success(f"Started review for {item['company']}")
                    if st.button("Reject", key=f"reject_{item['id']}", use_container_width=True):
                        st.error(f"Rejected {item['company']}")
    
    with tab2:
        st.markdown("### 🔍 Under Review")
        st.info("2 applications currently under review by compliance team")
    
    with tab3:
        st.markdown("### ✅ Approved Suppliers")
        st.success("142 verified suppliers on the platform")

def deal_management_page():
    st.markdown('<div class="main-header">Deal Management</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Active Deals", "Pending Approval", "Completed"])
    
    with tab1:
        st.markdown("### 🔄 Active Deals")
        
        deals = [
            {"id": "D-101", "buyer": "Global Traders", "seller": "ABC Mining", "mineral": "Copper Cathode", "value": 425000, "status": "In Transit"},
            {"id": "D-102", "buyer": "TechMetal Inc", "seller": "Zambia Exports", "mineral": "Graphite", "value": 150000, "status": "Quality Check"},
            {"id": "D-103", "buyer": "Industrial Buyers", "seller": "DRC Minerals", "mineral": "Coltan", "value": 675000, "status": "Escrow Held"},
        ]
        
        for deal in deals:
            with st.expander(f"{deal['id']} - {deal['mineral']} (${deal['value']:,})"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write(f"**Buyer:** {deal['buyer']}")
                    st.write(f"**Seller:** {deal['seller']}")
                
                with col2:
                    st.write(f"**Value:** ${deal['value']:,}")
                    st.write(f"**Status:** {deal['status']}")
                
                with col3:
                    if st.button("View Details", key=f"view_{deal['id']}", use_container_width=True):
                        st.info(f"Loading details for {deal['id']}")
    
    with tab2:
        st.markdown("### ⏳ Pending Admin Approval")
        st.warning("3 deals waiting for final approval")
    
    with tab3:
        st.markdown("### ✅ Completed Deals")
        st.success("87 deals completed successfully")

def bidding_control_page():
    st.markdown('<div class="main-header">Bidding Session Control</div>', unsafe_allow_html=True)
    
    st.markdown("### 🎯 Active Bidding Sessions")
    
    sessions = [
        {"id": "B-201", "mineral": "Copper Concentrate", "quantity": 1000, "bids": 12, "high_bid": 7100, "ends": "23:15:20"},
        {"id": "B-202", "mineral": "Graphite", "quantity": 250, "bids": 8, "high_bid": 1500, "ends": "05:45:10"},
        {"id": "B-203", "mineral": "Coltan", "quantity": 150, "bids": 15, "high_bid": 45200, "ends": "48:30:15"},
    ]
    
    for session in sessions:
        with st.container():
            col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
            
            with col1:
                st.write(f"**{session['id']}** - {session['mineral']}")
                st.write(f"Quantity: {session['quantity']} MT")
            
            with col2:
                st.write(f"**Bids:** {session['bids']}")
                st.write(f"**High:** ${session['high_bid']:,}")
            
            with col3:
                st.write(f"⏱️ {session['ends']}")
            
            with col4:
                if st.button("Extend", key=f"extend_{session['id']}", use_container_width=True):
                    st.info("Session extended by 24 hours")
                if st.button("Close", key=f"close_{session['id']}", use_container_width=True):
                    st.success("Bidding closed. Winner notified.")
        
        st.markdown("---")
    
    st.markdown("### ➕ Create New Bidding Session")
    if st.button("Start New Bidding", use_container_width=True):
        st.info("New bidding session form would appear here")

def reports_page():
    st.markdown('<div class="main-header">Reports & Analytics</div>', unsafe_allow_html=True)
    
    report_type = st.selectbox("Select Report Type", [
        "Platform Overview",
        "Trade Volume by Mineral",
        "User Growth",
        "Risk-Filtered Transactions",
        "Revenue Analysis",
        "Country-wise Distribution"
    ])
    
    col1, col2 = st.columns(2)
    with col1:
        st.date_input("From Date")
    with col2:
        st.date_input("To Date")
    
    if st.button("Generate Report", use_container_width=True):
        with st.spinner("Generating report..."):
            time.sleep(2)
        
        st.success("✅ Report generated successfully!")
        
        st.markdown("### 📊 Report Summary")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Deals", "87")
        with col2:
            st.metric("Trade Volume", "$12.4M")
        with col3:
            st.metric("Active Users", "156")
        with col4:
            st.metric("Success Rate", "94%")
        
        st.markdown("---")
        
        # Mock data for visualization
        report_data = pd.DataFrame({
            'Mineral': ['Copper Cathode', 'Copper Concentrate', 'Graphite', 'Coltan'],
            'Volume (MT)': [2500, 3200, 800, 450],
            'Value ($M)': [21.3, 23.0, 1.2, 20.2]
        })
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Volume by Mineral")
            st.bar_chart(report_data.set_index('Mineral')['Volume (MT)'])
        
        with col2:
            st.markdown("### Value by Mineral")
            st.bar_chart(report_data.set_index('Mineral')['Value ($M)'])
        
        if st.button("Download PDF Report", use_container_width=True):
            st.success("📄 PDF report downloaded!")
        
        if st.button("Export to Excel", use_container_width=True):
            st.success("📊 Excel file exported!")

# Run the app
if __name__ == "__main__":
    main()