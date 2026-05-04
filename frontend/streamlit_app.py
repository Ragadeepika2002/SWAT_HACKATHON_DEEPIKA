import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# Set up page and title
st.set_page_config(layout="wide", page_title="AI Campaign Copilot")

# Custom CSS for that "Gyanee" Look
# We define full-width gradient banners with centered text
st.markdown("""
<style>
    /* Full-width gradient banner */
    .gyanee-banner {
        background: linear-gradient(90deg, #1fa2ff 0%, #12d8fa 50%, #1fa2ff 100%);
        padding: 15px;
        color: white;
        text-align: center;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .gyanee-title {
        font-size: 20px !important;
        font-weight: bold;
        margin: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
    }
    /* Section banner */
    .gyanee-section-banner {
        background-color: #2e7d32;
        padding: 10px;
        color: white;
        text-align: center;
        border-radius: 8px;
        margin-top: 20px;
        margin-bottom: 10px;
    }
    .gyanee-section-title {
        font-size: 20px;
        font-weight: bold;
        margin: 0;
    }
</style>
""", unsafe_allow_html=True)


# --- 1. DATA LOADING ---
@st.cache_data(ttl=60)
def get_all_data():
    try: 
        response = requests.get("http://localhost:8000/campaigns/all")
        response.raise_for_status()
        res_json = response.json()
        
        if "error" in res_json:
            st.error(f"Backend Data Error: {res_json['error']}")
            return []
            
        return res_json.get("campaigns", [])
    except Exception as e: 
        st.error(f"Connection Error: Could not reach backend. Details: {e}")
        return []

raw_data = get_all_data()
df = pd.DataFrame(raw_data)

# --- 2. STATE MANAGEMENT ---
if "messages" not in st.session_state: 
    st.session_state.messages = []
if "view_mode" not in st.session_state:
    st.session_state.view_mode = "dashboard"

def toggle_view():
    if st.session_state.view_mode == "dashboard":
        st.session_state.view_mode = "chat"
    else:
        st.session_state.view_mode = "dashboard"

# --- 3. HEADER & NAVIGATION ---
# --- 3. HEADER & NAVIGATION ---
# Use a full-width container for the banner
with st.container():
    st.markdown("""
        <div class="gyanee-banner">
            <p class="gyanee-title"> Brief2Launch AI</p>
            <p style="margin-top: 10px; font-size: 14px; opacity: 0.9; max-width: 800px; margin-left: auto; margin-right: auto;">
                Brief2Launch is an intelligent Campaign Operations platform designed to bridge the gap between ambiguous briefs and launch-ready execution plans.
            </p>
        </div>
    """, unsafe_allow_html=True)

# Toggle button row
col1, col2, col3 = st.columns([0.8, 0.1, 0.1])
with col3:
    button_text = "📊 Dashboard" if st.session_state.view_mode == "chat" else "💬 Open Chat"
    if st.button(button_text, use_container_width=True):
        toggle_view()
        st.rerun()

st.divider()

# ==========================================
# 🛑 CHAT MODE VIEW
# ==========================================
if st.session_state.view_mode == "chat":
    import datetime
    hour = datetime.datetime.now().hour
    greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"
    
    st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 15px; padding: 20px; background: #ffffff; border-radius: 15px; margin-bottom: 25px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); border-left: 6px solid #1fa2ff;">
            <div style="position: relative;">
                <div style="width: 16px; height: 16px; background-color: #00d1b2; border-radius: 50%; box-shadow: 0 0 10px #00d1b2; animation: pulse 2s infinite;"></div>
            </div>
            <div>
                <span style="font-size: 24px; font-weight: 800; color: #1a1a1a; display: block; margin-bottom: 2px;">{greeting}!</span>
                <span style="font-size: 16px; color: #555; font-weight: 400;">Brief2Launch AI is online and ready for your next campaign.</span>
            </div>
        </div>
        <style>
            @keyframes pulse {{
                0% {{ transform: scale(0.9); box-shadow: 0 0 0 0 rgba(0, 209, 178, 0.4); }}
                70% {{ transform: scale(1.1); box-shadow: 0 0 0 12px rgba(0, 209, 178, 0); }}
                100% {{ transform: scale(0.9); box-shadow: 0 0 0 0 rgba(0, 209, 178, 0); }}
            }}
        </style>
    """, unsafe_allow_html=True)
    
    # Suggested Starters for Interactivity
    st.markdown("<p style='color: #666; margin-bottom: 5px;'>Quick Actions:</p>", unsafe_allow_html=True)
    starters = [
        "📈 Analyze budget gaps",
        "🎯 Target audience help",
        "💡 Channel suggestions",
        "📝 Create a new brief"
    ]
    
    s_cols = st.columns(len(starters))
    for i, starter in enumerate(starters):
        if s_cols[i].button(starter, use_container_width=True):
            # Strip emoji for the actual prompt
            clean_prompt = starter.split(" ", 1)[1] if " " in starter else starter
            st.session_state.messages.append({"role": "user", "content": clean_prompt})
            st.rerun()

    st.divider()
    
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]): 
            st.write(msg["content"])
            
    if prompt := st.chat_input("Type your marketing query or campaign details here..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.rerun()
        
# ==========================================
# 📊 DASHBOARD MODE VIEW
# ==========================================
else:
    # --- FILTERS (No Header) ---
    all_channels = []
    all_campaigns = []

    if not df.empty:
        if 'channels' in df.columns:
            all_channels = sorted(list(set(df['channels'].explode().dropna())))
        if 'campaign_name' in df.columns:
            all_campaigns = sorted(df['campaign_name'].unique().tolist())

    f_col1, f_col2 = st.columns(2)

    with f_col1:
        selected_channels = st.multiselect("Filter by Channels", options=all_channels, default=[])
    with f_col2:
        selected_campaigns = st.multiselect("Filter by Campaign Name", options=all_campaigns, default=[])

    filtered_df = df.copy()

    if selected_channels and not filtered_df.empty:
        filtered_df = filtered_df[filtered_df['channels'].apply(
            lambda x: isinstance(x, list) and any(ch in selected_channels for ch in x)
        )]
        
    if selected_campaigns and not filtered_df.empty:
        filtered_df = filtered_df[filtered_df['campaign_name'].isin(selected_campaigns)]

    # --- DYNAMIC DASHBOARD ---
    st.divider()

    if st.button("📄 Generate Executive Summary for Current View"):
        with st.spinner("Analyzing current data view..."):
            try:
                clean_data = filtered_df.fillna("").replace([float('inf'), float('-inf')], 0).to_dict(orient='records')
                summary_res = requests.post("http://localhost:8000/summarize", json=clean_data).json()
                st.info(summary_res.get("summary", "No summary available."))
            except Exception as e:
                st.error(f"Could not reach backend summary endpoint: {e}")

    if not filtered_df.empty:
        kpi1, kpi2, kpi3 = st.columns(3)
        kpi1.metric("Total Campaigns", len(filtered_df))
        
        if 'budget' in filtered_df.columns:
            total_budget = filtered_df['budget'].fillna(0).sum()
            kpi2.metric("Total Budget", f"${total_budget:,.0f}")
        else:
            kpi2.metric("Total Budget", "N/A")
            
        if 'business_objective' in filtered_df.columns:
            avg_target = filtered_df['business_objective'].str.extract(r'(\d+)').astype(float).mean()[0]
            kpi3.metric("Avg Target Conversion", f"{avg_target:.1f}%" if pd.notna(avg_target) else "N/A")
        else:
            kpi3.metric("Avg Target Conversion", "N/A")
        
        # --- CHARTS ROW 1: Budget & Channels ---
        c_col1, c_col2 = st.columns(2)
        
        with c_col1:
            if 'budget' in filtered_df.columns and 'campaign_name' in filtered_df.columns:
                plot_df = filtered_df.dropna(subset=['budget'])
                if not plot_df.empty:
                    fig_budget = go.Figure(data=[go.Bar(x=plot_df['campaign_name'], y=plot_df['budget'], marker_color='#1f77b4')])
                    fig_budget.update_layout(title="Budget Allocation by Campaign")
                    st.plotly_chart(fig_budget, use_container_width=True)
                    
        with c_col2:
            if 'channels' in filtered_df.columns:
                ch_counts = filtered_df['channels'].explode().dropna().value_counts().reset_index()
                ch_counts.columns = ['Channel', 'Count']
                fig_ch = px.pie(ch_counts, values='Count', names='Channel', title="Channel Distribution", hole=0.4)
                st.plotly_chart(fig_ch, use_container_width=True)
                
        # --- CHARTS ROW 2: Campaign DNA (Green Gyanee style) ---
        # 🔹 NEW BANNER and SUBTITLE
        st.markdown("""
            <h3 style='margin-top: 30px; margin-bottom: 5px; color: #2e7d32; font-weight: bold;'>
                 Campaign DNA
            </h3>
            <p style='color: #666; font-style: italic; margin-bottom: 20px;'>
                A strategic breakdown of campaign architecture, mapping target audiences against success metrics, timelines, and execution constraints.
            </p>
        """, unsafe_allow_html=True)

        
        r2_col1, r2_col2 = st.columns(2)
        
        with r2_col1:
            if 'target_audience' in filtered_df.columns:
                ta_counts = filtered_df['target_audience'].value_counts().reset_index()
                ta_counts.columns = ['Audience', 'Count']
                fig_ta = px.bar(ta_counts, x='Count', y='Audience', orientation='h', title="Target Audience Distribution", color_discrete_sequence=['#ff7f0e'])
                fig_ta.update_layout(yaxis={'categoryorder':'total ascending'}) 
                st.plotly_chart(fig_ta, use_container_width=True)
                
        with r2_col2:
            if 'success_metrics' in filtered_df.columns:
                sm_counts = filtered_df['success_metrics'].value_counts().reset_index()
                sm_counts.columns = ['Metric', 'Count']
                fig_sm = px.pie(sm_counts, values='Count', names='Metric', title="Primary Success Metrics", hole=0.3)
                st.plotly_chart(fig_sm, use_container_width=True)

        # --- CHARTS ROW 3: Timeline & Constraints ---
        r3_col1, r3_col2 = st.columns(2)
        
        with r3_col1:
            if 'timeline' in filtered_df.columns:
                tl_counts = filtered_df['timeline'].value_counts().reset_index()
                tl_counts.columns = ['Timeline', 'Count']
                fig_tl = px.pie(tl_counts, values='Count', names='Timeline', title="Campaign Timelines", hole=0.3, color_discrete_sequence=px.colors.sequential.Teal)
                st.plotly_chart(fig_tl, use_container_width=True)

        with r3_col2:
            if 'constraints' in filtered_df.columns:
                con_counts = filtered_df['constraints'].value_counts().reset_index()
                con_counts.columns = ['Constraint', 'Count']
                fig_con = px.bar(con_counts, x='Count', y='Constraint', orientation='h', title="Campaign Constraints", color_discrete_sequence=['#d62728'])
                fig_con.update_layout(yaxis={'categoryorder':'total ascending'})
                st.plotly_chart(fig_con, use_container_width=True)
                
    else:
        st.warning("No campaigns match the selected filters. Please clear the filters to see all data.")

# ==========================================
# 🧠 BACKEND CHAT LOGIC (Runs regardless of view)
# ==========================================
if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    with st.spinner("Copilot is thinking..."):
        try:
            user_message = st.session_state.messages[-1]["content"]
            payload = {"session_id": "demo", "message": user_message}
            res = requests.post("http://localhost:8000/chat", json=payload).json()
            
            if res.get("type") == "questions":
                q_list = res.get("data", {}).get("questions", [])
                if q_list:
                    reply = "To build a great plan, I need a few more details:\n\n"
                    for q in q_list:
                        question_text = q.get('question', q) if isinstance(q, dict) else q
                        reply += f"- **{question_text}**\n"
                    reply += "\n*Please provide all your answers in one message!*"
                else:
                    reply = "Can you provide a bit more context about your campaign?"
                    
            elif res.get("type") == "error":
                reply = f"🚨 Validation Error: {res.get('message', 'Invalid format.')}"
                
            elif res.get("type") == "result":
                data = res.get("data", {})
                plan = data.get("plan", {})
                impact = data.get("impact", {})
                exec_plan = plan.get("execution_plan", plan)
                
                reply = "### 🚀 Campaign Plan Generated!\n\n"
                reply += f"**Timeline:** {exec_plan.get('timeline', 'N/A')}\n\n"
                
                budget_split = exec_plan.get('budget_split', {})
                if budget_split and isinstance(budget_split, dict):
                    reply += "**💰 Budget Allocation:**\n"
                    for ch, amt in budget_split.items():
                        reply += f"- {ch}: ${amt:,}\n"
                        
                reply += f"\n**✍️ Copy Guidelines:** {exec_plan.get('copy_guidelines', 'N/A')}\n"
                
                reply += "\n### 📊 Impact Forecast\n"
                reply += f"- **Predicted Conversion:** {impact.get('predicted_conversion_rate', 'N/A')}%\n"
                reply += f"- **Target Gap:** {impact.get('gap', 'N/A')}%\n"
                reply += f"- **Risk Level:** {impact.get('risk_level', 'N/A')}\n"
                
                if impact.get("recommendations"):
                    reply += "\n**💡 AI Recommendations to close the gap:**\n"
                    for rec in impact.get("recommendations", []):
                        reply += f"- {rec}\n"
                        
            else:
                reply = res.get("message", str(res.get("data", "Request processed.")))
            
            st.session_state.messages.append({"role": "assistant", "content": reply})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": f"🚨 Backend error: {e}"})
            
    st.rerun()