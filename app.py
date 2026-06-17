import streamlit as st
import pandas as pd
import os
from datetime import datetime
import time

# --- Configuration ---
st.set_page_config(
    page_title="AutoServicePro | Workshop Management System",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Constants & Paths ---
DATA_DIR = "data"
REPORTS_DIR = "reports"
CUSTOMERS_FILE = os.path.join(DATA_DIR, "customers.txt")
INVENTORY_FILE = os.path.join(DATA_DIR, "parts_inventory.txt")
HISTORY_FILE = os.path.join(DATA_DIR, "service_history.txt")

# Ensure directories exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# --- Custom CSS (Academic/Professional Theme) ---
def inject_custom_css():
    st.markdown("""
    <style>
        /* Import Inter Font */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        
        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
        }
        
        /* Dark Theme Backgrounds & Text */
        .stApp {
            background-color: #0E1117;
            color: #FAFAFA;
        }
        
        /* Headers */
        h1, h2, h3 {
            color: #FFFFFF;
            font-weight: 700;
        }
        
        .hero-title {
            font-size: 3rem;
            font-weight: 800;
            background: -webkit-linear-gradient(45deg, #4A90E2, #50E3C2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
        }
        
        .hero-subtitle {
            font-size: 1.2rem;
            color: #B0B0B0;
            margin-bottom: 2rem;
        }
        
        /* Cards/Containers */
        .stMetric {
            background-color: #161B22;
            padding: 15px;
            border-radius: 8px;
            border: 1px solid #30363D;
        }
        
        /* Tables */
        .dataframe {
            font-size: 0.9rem !important;
        }
        
        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #010409;
        }
        
        /* Custom Card Class */
        .feature-card {
            background-color: #161B22;
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #30363D;
            margin-bottom: 20px;
            transition: transform 0.2s;
        }
        .feature-card:hover {
            transform: translateY(-5px);
            border-color: #58A6FF;
        }
        
        /* Academic Block */
        .academic-block {
            background-color: #0D1117;
            border-left: 4px solid #58A6FF;
            padding: 15px;
            margin-top: 20px;
            margin-bottom: 40px;
        }
    </style>
    """, unsafe_allow_html=True)

# --- Data Handling Helper Functions ---

def load_data(filepath):
    """Loads CSV data from a text file into a Pandas DataFrame."""
    if not os.path.exists(filepath):
        return pd.DataFrame()
    try:
        if os.stat(filepath).st_size == 0:
            return pd.DataFrame()
        return pd.read_csv(filepath)
    except Exception as e:
        st.error(f"Error loading {filepath}: {e}")
        return pd.DataFrame()

def save_registration(reg, owner, model, service, priority):
    """Appends a new vehicle registration to customers.txt."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Priority is passed directly as string
    
    # Header: RegistrationNumber,OwnerName,Model,ServiceType,Priority,Timestamp,Status
    line = f"{reg},{owner},{model},{service},{priority},{timestamp},Pending\n"
    
    try:
        with open(CUSTOMERS_FILE, "a") as f:
            f.write(line)
        return True
    except Exception as e:
        st.error(f"Error saving data: {e}")
        return False

# --- UI Modules ---

def show_home():
    st.markdown('<div class="hero-title">AutoServicePro</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-subtitle">Advanced Automobile Workshop Management System</div>', unsafe_allow_html=True)
    
    # -- Academic Identity Block --
    st.markdown("""
    <div class="academic-block">
        <h4>🎓 Project Identity</h4>
        <ul>
            <li><strong>Developed By:</strong> M. Saim Ali & Yumna Sajal</li>
            <li><strong>Course:</strong> Data Structures & Algorithms (CS-201)</li>
            <li><strong>Backend Architecture:</strong> C++ (Linked Lists, Queues, BST)</li>
            <li><strong>Frontend Interface:</strong> Python (Streamlit)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### System Architecture & Features")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h4>📋 Vehicle Registration & Queuing</h4>
            <p>Implements <strong>Priority Queues</strong> for emergency vehicles and <strong>First-In-First-Out (FIFO)</strong> for standard service requests. Data is persisted to text files for C++ backend processing.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>🛠️ Service Management</h4>
            <p>Utilizes <strong>Round Robin Scheduling</strong> logic for mechanic assignment to ensure balanced workload distribution across the workshop.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h4>📦 Smart Inventory System</h4>
            <p>Tracks spare parts using efficient lookups. Features real-time stock monitoring, low-stock alerts, and categorical organization of 25+ automotive components.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="feature-card">
            <h4>🔄 File-Based Integration</h4>
            <p>Frontend and Backend communicate via structured CSV/Text files. The C++ core processes algorithms, while this Python interface handles Data Entry, Visualization, and Reporting.</p>
        </div>
        """, unsafe_allow_html=True)

def show_inventory():
    st.title("📦 Parts Inventory")
    st.markdown("Real-time stock levels and pricing.")
    
    df = load_data(INVENTORY_FILE)
    
    if df.empty:
        st.warning("Inventory database is empty or file not found.")
        return

    # Metrics
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Total Unique Parts", len(df))
    with c2:
        total_stock = df['Quantity'].sum() if 'Quantity' in df.columns else 0
        st.metric("Total Items in Stock", total_stock)
    with c3:
        # Count low stock
        low_stock_count = 0
        if 'StockStatus' in df.columns:
            low_stock_count = len(df[df['StockStatus'].isin(['Low Stock', 'Critical'])])
        st.metric("Low Stock Alerts", low_stock_count, delta_color="inverse")

    st.divider()

    # Search & Filter
    col_search, col_filter = st.columns([2, 1])
    with col_search:
        search_query = st.text_input("Search Part Name or ID", placeholder="Type to search...")
    with col_filter:
        categories = ["All"] + sorted(df['Category'].unique().tolist()) if 'Category' in df.columns else ["All"]
        category_filter = st.selectbox("Category Filter", categories)

    # Filtering Logic
    filtered_df = df.copy()
    if category_filter != "All":
        filtered_df = filtered_df[filtered_df['Category'] == category_filter]
    
    if search_query:
        filtered_df = filtered_df[
            filtered_df['PartName'].astype(str).str.contains(search_query, case=False) | 
            filtered_df['PartID'].astype(str).str.contains(search_query, case=False)
        ]

    # Display Table
    st.dataframe(
        filtered_df,
        width='stretch',
        hide_index=True,
        column_config={
            "UnitPrice": st.column_config.NumberColumn("Price (PKR)", format="Rs. %.0f"),
            "Quantity": st.column_config.ProgressColumn("Stock Level", format="%d", min_value=0, max_value=100),
            "StockStatus": st.column_config.TextColumn("Status")
        }
    )

def show_register():
    st.title("📝 Vehicle Registration")
    st.markdown("Add a new vehicle to the service queue.")
    
    with st.container():
        st.markdown("#### Vehicle Details")
        
        col1, col2, col3 = st.columns(2)
        with col1:
            reg_no = st.text_input("Registration Number (e.g., ABC-123)")
            model = st.text_input("Vehicle Model (e.g., Toyota Camry)")
            service_opts = [
                "General Maintenance", "Oil Change", "Brake Repair", "Tire Replacement", 
                "Engine Diagnostics", "AC Service & Repair", "Suspension Work", 
                "Clutch & Gearbox", "Electrical & Wiring", "Denting & Painting",
                "Car Wash & Detailing", "Performance Tuning", "Battery Replacement", 
                "Radiator Service", "Wheel Alignment"
            ]
            service_type = st.selectbox("Service Required", service_opts)
        
        with col2:
            owner = st.text_input("Owner Name")
            priority = st.selectbox("Priority Level", ["Low", "Medium", "Critical"], 
                                  help="Select urgency level for the service.")
            
            

        
        st.markdown("---")
        submitted = st.button("Confirm Registration", type="primary", use_container_width=True)
        
        
        if submitted:
            if not reg_no or not owner or not model:
                st.error("Please complete all fields marked.")
            else:
                if save_registration(reg_no, owner, model, service_type, priority):
                    st.success("Vehicle registered successfully! Added to Queue.")
                    st.balloons()

def complete_service(reg_no, mechanic, parts, labor_time, cost):
    """
    Simulates Dequeue Operation:
    1. Reads pending queue (customers.txt)
    2. Identifies and removes target vehicle
    3. Writes to history (service_history.txt)
    4. Rewrites pending queue
    """
    try:
        # 1. Read Pending
        if not os.path.exists(CUSTOMERS_FILE): return False
        with open(CUSTOMERS_FILE, "r") as f:
            lines = f.readlines()
        
        header = lines[0]
        data_lines = lines[1:]
        
        new_queue = []
        target_vehicle = None
        
        # 2. Find & Remove (Dequeue)
        for line in data_lines:
            if line.startswith(f"{reg_no},"):
                target_vehicle = line.strip().split(",")
            else:
                new_queue.append(line)
        
        if not target_vehicle:
            # Fallback (maybe already processed?)
            return False
            
        # Vehicle Data: RegistrationNumber,OwnerName,Model,ServiceType,Priority,Timestamp,Status
        veh_reg = target_vehicle[0]
        veh_owner = target_vehicle[1]
        veh_model = target_vehicle[2]
        veh_service = target_vehicle[3]
        veh_prio = target_vehicle[4] # Keep priority for history? Optional but good.
        
        # 3. Append to History
        # NEW Format: RegistrationNumber,MechanicName,ServiceType,PartsUsed,LaborTime,TotalCost,CompletionTime,OwnerName,Model,Priority
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        history_entry = f"{veh_reg},{mechanic},{veh_service},{parts},{labor_time},{cost},{timestamp},{veh_owner},{veh_model},{veh_prio}\n"
        
        with open(HISTORY_FILE, "a") as f:
            f.write(history_entry)
            
        # 4. Rewrite Queue (Commit Dequeue)
        with open(CUSTOMERS_FILE, "w") as f:
            f.write(header)
            f.writelines(new_queue)
            
        return True
        
    except Exception as e:
        st.error(f"Critical Error during file operations: {e}")
        return False

def show_queues():
    st.title("⏳ Service Queue Monitor")
    
    df = load_data(CUSTOMERS_FILE)
    if df.empty:
        st.info("No vehicles currently in queue.")
        return

    # --- Live Queue Monitor ---
    st.markdown("### 🚦 Priority Sorted List")
    st.info("Vehicles are sorted by Urgency (Critical > Medium > Low) and then Arrival Time.")

    # Sort Logic
    # 1. Map Priority to Int
    priority_map = {
        "Critical": 3, "Priority": 3, "1": 3,
        "Medium": 2, 
        "Low": 1, "Normal": 1, "0": 1
    }
    
    # Ensure 'Priority' exists
    if 'Priority' not in df.columns:
        df['Priority'] = "Normal"
        
    df['p_score'] = df['Priority'].astype(str).map(lambda x: priority_map.get(x, 1))
    
    # 2. Sort: Score Descending, Timestamp Ascending
    if 'Timestamp' in df.columns:
        df = df.sort_values(by=['p_score', 'Timestamp'], ascending=[False, True])
    else:
        df = df.sort_values(by=['p_score'], ascending=[False])

    # --- Display List with Expanders ---
    for i, (index, row) in enumerate(df.iterrows()):
        reg = row['RegistrationNumber']
        p_level = row['Priority']
        model = row['Model']
        service = row['ServiceType']
        owner = row.get('OwnerName', 'Unknown')
        
        # Color Coding Icon
        score = row['p_score']
        icon = "🟢"
        if score == 3: icon = "🔴" # Critical
        elif score == 2: icon = "🟠" # Medium
        
        # Helper Text
        p_text = p_level if p_level in ["Critical", "Medium", "Low"] else ("Critical" if score==3 else "Low")

        label = f"#{i+1} | {icon} [{p_text}] **{model}** ({reg}) — {service}"
        
        with st.expander(label, expanded=(i==0)): # Expand top item by default
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"**Owner:** {owner}")
                st.markdown(f"**Arrived:** {row.get('Timestamp', 'N/A')}")
            with c2:
                st.markdown(f"**Service Type:** {service}")
                st.markdown(f"**Priority Status:** {p_text}")
            
            st.divider()
            
            # --- Embedded Service Form ---
            st.subheader("🛠️ Perform Service")
            
            with st.form(key=f"form_{reg}_{i}"):
                # Mechanics Roster
                mechanics_data = {
                    "Engine": "Ustad Rashid (Engine Specialist)",
                    "Electric": "Ahmed Zia (Electrician)",
                    "Wiring": "Ahmed Zia (Electrician)",
                    "Suspension": "Mushtaq Ajmal (Suspension)",
                    "Dent": "Karigar Asif (Denting/Painting)",
                    "Paint": "Karigar Asif (Denting/Painting)",
                    "AC": "Alim Yakoob (AC Specialist)",
                    "Cooling": "Alim Yakoob (AC Specialist)",
                    "Radiator": "Alim Yakoob (AC Specialist)",
                    "Oil": "Rizwan Ullah (Quick Service)",
                    "Wash": "Haziq Shahid (Detailing)",
                    "Detailing": "Haziq Shahid (Detailing)",
                    "Tuning": "Muhammad Zain (Senior Mechanic)",
                    "Alignment": "Muhammad Zain (Senior Mechanic)"
                }
                
                # Full List for Dropdown
                mechanics_list = [
                    "Ustad Rashid (Engine Specialist)",
                    "Karigar Asif (Denting/Painting)",
                    "Mushtaq Ajmal (Suspension)",
                    "Alim Yakoob (AC Specialist)",
                    "Jamal Khan (General Mechanic)",
                    "Ahmed Zia (Electrician)",
                    "Rizwan Ullah (Quick Service)",
                    "Haziq Shahid (Detailing)",
                    "Muhammad Zain (Senior Mechanic)"
                ]

                # --- 1. Smart Mechanic Finding & Round Robin ---
                # Smart Logic: Check expertise.
                # Round Robin: If no specialist, cycle through generalists.
                
                default_mech_index = 0
                match_found = False
                
                # Check for keywords in Service Type to auto-select specialist
                for key, mech_name in mechanics_data.items():
                    if key.lower() in service.lower():
                        try:
                            default_mech_index = mechanics_list.index(mech_name)
                            match_found = True
                            break
                        except ValueError:
                            pass
                
                # if not match_found, use Round Robin Logic (FR3)
                if not match_found:
                    # Circular Index from Session State
                    if 'rr_counter' not in st.session_state:
                        st.session_state.rr_counter = 0
                    
                    # Cycle through list length
                    rr_idx = st.session_state.rr_counter % len(mechanics_list)
                    default_mech_index = rr_idx

                # --- 2. Smart Part Filtering ---
                # Load Inventory
                inv_df = load_data(INVENTORY_FILE)
                recommended_parts = []
                other_parts = []
                
                if not inv_df.empty:
                    # Tokenize Model Name (e.g. "Suzuki Swift" -> ["suzuki", "swift"])
                    model_keywords = [k.lower() for k in model.split()]
                    
                    for _, r in inv_df.iterrows():
                        p_name = r['PartName']
                        p_str = f"{p_name} (ID: {r['PartID']})"
                        
                        # Logic: If part name contains any model keyword OR is generic (Fluid, Oil, Bulb)
                        is_match = False
                        
                        # Direct Keyword Match
                        for k in model_keywords:
                            if k in p_name.lower():
                                is_match = True
                                break
                        
                        # Generic Categories Match
                        if any(x in p_name.lower() for x in ["oil", "fluid", "bulb", "cleaner", "shampoo", "cloth", "filter", "plug"]):
                            is_match = True

                        if is_match:
                            recommended_parts.append(p_str)
                        else:
                            other_parts.append(p_str)

                # Toggle for UI
                show_all = st.checkbox("Show Non-Recommended Parts (Universal/Other)", value=False, key=f"chk_{reg}_{i}")
                
                final_options = recommended_parts + other_parts if show_all else recommended_parts
                if not final_options: final_options = recommended_parts + other_parts

                mc1, mc2 = st.columns(2)
                with mc1:
                    mech = st.selectbox("Assign Mechanic", mechanics_list, index=default_mech_index, key=f"mech_{reg}_{i}")
                    labor = st.number_input("Labor (Mins)", min_value=15, value=45, key=f"labor_{reg}_{i}")
                with mc2:
                    parts = st.multiselect("Recommended Parts", final_options, key=f"parts_{reg}_{i}")
                    cost = st.number_input("Total Cost (PKR)", min_value=0, step=500, key=f"cost_{reg}_{i}")
                
                # Submit
                if st.form_submit_button("✅ Mark Service Complete", type="primary"):
                    clean_parts = "; ".join(parts) if parts else "None"
                    success = complete_service(reg, mech, clean_parts, labor, cost)
                    if success:
                        # Increment RR Counter only on success and if generic
                        if not match_found:
                            st.session_state.rr_counter = st.session_state.get('rr_counter', 0) + 1
                            
                        st.success(f"Vehicle {reg} processed!")
                        time.sleep(1)
                        st.rerun()

def undo_last_service():
    """FR5: Undo Last Service (Stack Pop Operation)."""
    try:
        # Read History (Stack)
        if not os.path.exists(HISTORY_FILE): return False
        with open(HISTORY_FILE, "r") as f:
            lines = f.readlines()
            
        if len(lines) <= 1: # Only header
            st.warning("History Stack Underflow (No actions to undo).")
            return False
            
        # Pop Top (Last Line)
        last_entry = lines[-1].strip().split(",")
        remaining_history = lines[:-1]
        
        # Parse Popped Entry to restore Customer
        # History updated format: Reg,Mech,Service,Parts,Labor,Cost,Time,Owner,Model,Priority
        # We need: Reg,Owner,Model,Service,Priority,Time,Status
        
        reg = last_entry[0]
        # Check if we have extended metadata (index 7,8,9)
        if len(last_entry) >= 10:
            owner = last_entry[7]
            model = last_entry[8]
            prio = last_entry[9]
        else:
            owner = "Unknown (Restored)"
            model = "Unknown (Restored)"
            prio = "Normal"
            
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        restored_customer = f"{reg},{owner},{model},{last_entry[2]},{prio},{timestamp},Pending\n"
        
        # Write back History (Pop)
        with open(HISTORY_FILE, "w") as f:
            f.writelines(remaining_history)
            
        # Write back Customer (Push to Queue)
        with open(CUSTOMERS_FILE, "a") as f:
            f.write(restored_customer)
            
        return True
    except Exception as e:
        st.error(f"Undo Failed: {e}")
        return False

def show_history():
    st.title("📜 Service History")
    
    # --- FR5: Undo Stack Control ---
    c1, c2 = st.columns([0.8, 0.2])
    with c1:
        st.caption("View past service records.")
    with c2:
        if st.button("↩️ Undo Last Service"):
            if undo_last_service():
                st.toast("Last service undone! Vehicle returned to queue.", icon="🔙")
                time.sleep(1)
                st.rerun()

    df = load_data(HISTORY_FILE)
    if df.empty:
        st.info("No service history records found.")
    else:
        st.dataframe(df, width='stretch', hide_index=True)
        
        # --- Mechanics Status Monitor ---
        st.divider()
        st.subheader("👨‍🔧 Mechanic Performance (Today)")
        if 'MechanicName' in df.columns:
            status_df = df['MechanicName'].value_counts().reset_index()
            status_df.columns = ['Mechanic', 'Vehicles Serviced']
            st.dataframe(status_df, use_container_width=True)

def show_vehicle_search():
    """FR7: Search Vehicle (BST Lookup Simulation)."""
    st.title("🔍 Vehicle Lookup")
    
    query = st.text_input("Enter Registration Number", placeholder="e.g. ABC-123").strip()
    
    if query:
        st.markdown(f"### Results for `{query}`")
        found = False
        
        # 1. Search Queue
        q_df = load_data(CUSTOMERS_FILE)
        if not q_df.empty:
            match = q_df[q_df['RegistrationNumber'].astype(str).str.contains(query, case=False)]
            if not match.empty:
                st.info("📍 Currently in Service Queue")
                st.dataframe(match, hide_index=True)
                found = True
                
        # 2. Search History
        h_df = load_data(HISTORY_FILE)
        if not h_df.empty:
            match_h = h_df[h_df['RegistrationNumber'].astype(str).str.contains(query, case=False)]
            if not match_h.empty:
                st.success("✅ Found in Service History")
                st.dataframe(match_h, hide_index=True)
                found = True
                
        if not found:
            st.warning("Vehicle not found in database.")

# --- Main App Logic ---

def main():
    inject_custom_css()
    
    # Sidebar Navigation
    with st.sidebar:
        st.title("AutoServicePro")
    
        
        menu = st.radio("Navigation", 
            ["Home", "Parts Inventory", "Register Vehicle", "View Queues", "Service History", "Vehicle Lookup"],
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        st.markdown("**Status:** System Online")

    # Routing
    if menu == "Home":
        show_home()
    elif menu == "Parts Inventory":
        show_inventory()
    elif menu == "Register Vehicle":
        show_register()
    elif menu == "View Queues":
        show_queues()
    elif menu == "Service History":
        show_history()
    elif menu == "Vehicle Lookup":
        show_vehicle_search()

if __name__ == "__main__":
    main()
