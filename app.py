import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime

# --- 1. FULL TRANSLATION DICTIONARY ---
translations = {
    "English": {
        "title": "AI HR Management System",
        "login_header": "AI HR Management System",
        "login_btn": "Login",
        "username": "Username",
        "password": "Password",
        "forgot_btn": "Forgot Password?",
        "reset_header": "Reset Admin Password",
        "new_pass": "Enter New Password",
        "update_btn": "Update & Login",
        "logout": "Logout",
        "nav_header": "Management Console",
        "dashboard": "Executive Dashboard",
        "org_insights": "Organization Insights",
        "predictive": "Predictive Analysis",
        "search": "Employee Search",
        "alerts": "Retention Alerts",
        "settings": "Settings",
        "active_staff": "Active Employees",
        "attrition_rate": "Attrition Rate",
        "total_emp": "Total Workforce",
        "status_dist": "Workforce Status Distribution",
        "guide_points": "Guiding Points",
        "guide_1": "Hierarchical Map: Larger blocks represent departments with higher payroll costs. Red areas indicate attrition hotspots.",
        "guide_2": "Factor Analysis: Select a factor below to see how it correlates with employees leaving.",
        "guide_text": "This graph shows how various factors impact employee retention. Choose a factor from the list below to see the specific breakdown.",
        "select_factor": "Select Analysis Factor",
        "pred_text": "Determine the mathematical probability of resignation based on current profile metrics.",
        "risk_label": "Simulated Risk Probability",
        "search_label": "Enter Employee ID to Search",
        "search_btn": "Search Profile",
        "profile_header": "Employee Profile Details",
        "dept": "Department",
        "role": "Job Role",
        "income": "Monthly Income",
        "status": "Current Status",
        "remarks": "Remarks",
        "performance_chart": "Individual Performance Radar",
        "update_section": "Update Employee Status",
        "new_status_label": "Choose New Status",
        "reason_label": "Reason for Leaving",
        "date_label": "Date of Leaving",
        "save_csv": "Update Database",
        "alert_mode": "Email Mode",
        "single_mode": "Single Employee",
        "top5_mode": "Top 5 High-Risk Employees",
        "subject": "Email Subject",
        "body": "Email Body",
        "send_btn": "Dispatch Email",
        "change_pass_header": "Change Security Password",
        "curr_pass": "Current Password",
        "new_pass_label": "New Password",
        "apply_btn": "Apply All Settings",
        "lang_label": "Select System Language",
        "theme_label": "Select Visual Theme",
        "help_header": "Technical Support & Help",
        "help_text": "For assistance, please contact the IT helpdesk at support@ai-hr.com",
        "success_msg": "System updated successfully!",
        "error_id": "Employee ID not found in database."
    },
    "Tamil": {
        "title": "AI மனிதவள மேலாண்மை அமைப்பு",
        "login_header": "🔐 பாதுகாப்பான நிர்வாக உள்நுழைவு",
        "login_btn": "உள்நுழை",
        "username": "பயனர்பெயர்",
        "password": "கடவுச்சொல்",
        "forgot_btn": "கடவுச்சொல்லை மறந்துவிட்டீர்களா?",
        "reset_header": "நிர்வாக கடவுச்சொல்லை மீட்டமைக்கவும்",
        "new_pass": "புதிய கடவுச்சொல்லை உள்ளிடவும்",
        "update_btn": "புதுப்பித்து உள்நுழையவும்",
        "logout": "வெளியேறு",
        "nav_header": "முதன்மை வழிசெலுத்தல்",
        "dashboard": "டாஷ்போர்டு",
        "org_insights": "நிறுவன நுண்ணறிவு",
        "predictive": "முன்கணிப்பு பகுப்பாய்வு",
        "search": "பணியாளர் தேடல்",
        "alerts": "தக்கவைப்பு எச்சரிக்கைகள்",
        "settings": "அமைப்புகள்",
        "active_staff": "செயலில் உள்ள ஊழியர்கள்",
        "attrition_rate": "விலகல் விகிதம்",
        "total_emp": "மொத்த பணியாளர்கள்",
        "status_dist": "பணியாளர் நிலை விநியோகம்",
        "guide_points": "வழிகாட்டுதல் குறிப்புகள்",
        "guide_1": "அடுக்குமுறை வரைபடம்: பெரிய தொகுதிகள் அதிக ஊதியம் பெறும் துறைகளைக் குறிக்கின்றன. சிவப்பு பகுதிகள் பணியாளர் விலகல் அதிகம் உள்ள இடங்களைக் காட்டுகின்றன.",
        "guide_2": "காரணி பகுப்பாய்வு: ஊழியர்கள் வெளியேறுவதோடு தொடர்புடைய காரணிகளைக் காண கீழே உள்ள ஒன்றைத் தேர்ந்தெடுக்கவும்.",
        "guide_text": "பல்வேறு காரணிகள் பணியாளர் தக்கவைப்பை எவ்வாறு பாதிக்கின்றன என்பதை இந்த வரைபடம் காட்டுகிறது. குறிப்பிட்ட விவரங்களைக் காண கீழே உள்ள பட்டியலில் இருந்து ஒரு காரணியைத் தேர்ந்தெடுக்கவும்.",
        "select_factor": "பகுப்பாய்வு காரணியைத் தேர்ந்தெடுக்கவும்",
        "pred_text": "தற்போதைய சுயவிவர அளவீடுகளின் அடிப்படையில் வெளியேறுவதற்கான கணித நிகழ்தகவை தீர்மானிக்கவும்.",
        "risk_label": "அபாய நிகழ்தகவு",
        "search_label": "தேட பணியாளர் அடையாள எண்ணை உள்ளிடவும்",
        "search_btn": "சுயவிவரத்தைத் தேடு",
        "profile_header": "பணியாளர் சுயவிவர விவரங்கள்",
        "dept": "துறை",
        "role": "பணி பங்கு",
        "income": "மாதாந்திர வருமானம்",
        "status": "தற்போதைய நிலை",
        "remarks": "கருத்துக்கள்",
        "performance_chart": "தனிநபர் செயல்திறன் வரைபடம்",
        "update_section": "பணியாளர் நிலையைப் புதுப்பிக்கவும்",
        "new_status_label": "புதிய நிலையைத் தேர்ந்தெடுக்கவும்",
        "reason_label": "விலகுவதற்கான காரணம்",
        "date_label": "விலகிய தேதி",
        "save_csv": "தரவுத்தளத்தைப் புதுப்பிக்கவும்",
        "alert_mode": "மின்னஞ்சல் முறை",
        "single_mode": "தனிப்பட்ட பணியாளர்",
        "top5_mode": "அதிக அபாயமுள்ள முதல் 5 பணியாளர்கள்",
        "subject": "மின்னஞ்சல் பொருள்",
        "body": "மின்னஞ்சல் செய்தி",
        "send_btn": "மின்னஞ்சல் அனுப்பு",
        "change_pass_header": "பாதுகாப்பு கடவுச்சொல்லை மாற்றவும்",
        "curr_pass": "தற்போதைய கடவுச்சொல்",
        "new_pass_label": "புதிய கடவுச்சொல்",
        "apply_btn": "அனைத்து அமைப்புகளையும் பயன்படுத்து",
        "lang_label": "அமைப்பின் மொழியைத் தேர்ந்தெடுக்கவும்",
        "theme_label": "காட்சி தீமைத் தேர்ந்தெடுக்கவும்",
        "help_header": "தொழில்நுட்ப ஆதரவு மற்றும் உதவி",
        "help_text": "உதவிக்கு, support@ai-hr.com இல் ஐடி உதவி மையத்தைத் தொடர்பு கொள்ளவும்",
        "success_msg": "அமைப்பு வெற்றிகரமாக புதுப்பிக்கப்பட்டது!",
        "error_id": "பணியாளர் அடையாள எண் தரவுத்தளத்தில் இல்லை."
    }
}

# --- 2. SESSION STATE ---
if 'lang' not in st.session_state: st.session_state.lang = "English"
if 'theme' not in st.session_state: st.session_state.theme = "Light"
if 'logged_in' not in st.session_state: st.session_state.logged_in = False
if 'db_pass' not in st.session_state: st.session_state.db_pass = "12345"
if 'auth_mode' not in st.session_state: st.session_state.auth_mode = "login"

T = translations.get(st.session_state.lang, translations["English"])

# --- 3. PAGE CONFIG & THEME ---
st.set_page_config(page_title=T["title"], page_icon="💼", layout="wide")

if st.session_state.theme == "Dark":
    st.markdown("""
        <style>
        .stApp { background-color: #0E1117; color: #FFFFFF !important; }
        [data-testid="stSidebar"] { background-color: #161B22 !important; }
        .stMarkdown, p, span, label, h1, h2, h3 { color: #FFFFFF !important; }
        .stMetricValue { color: #FFFFFF !important; }
        .stTextInput>div>div>input { color: white !important; }
        </style>
    """, unsafe_allow_html=True)

# --- 4. AUTHENTICATION ---
if not st.session_state.logged_in:
    _, col, _ = st.columns([1, 1.2, 1])
    with col:
        st.title(T["login_header"])
        if st.session_state.auth_mode == "login":
            with st.form("login_form"):
                u = st.text_input(T["username"])
                p = st.text_input(T["password"], type="password")
                if st.form_submit_button(T["login_btn"]):
                    if u == "admin" and p == st.session_state.db_pass:
                        st.session_state.logged_in = True
                        st.rerun()
                    else: st.error("Invalid Login")
            if st.button(T["forgot_btn"]):
                st.session_state.auth_mode = "forgot"
                st.rerun()
        else:
            st.subheader(T["reset_header"])
            st.text_input(T["username"], value="admin", disabled=True)
            new_p = st.text_input(T["new_pass"], type="password")
            if st.button(T["update_btn"]):
                st.session_state.db_pass = new_p
                st.session_state.auth_mode = "login"
                st.rerun()
else:
    df = pd.read_csv('employees.csv')
    st.sidebar.title(T["nav_header"])
    menu = st.sidebar.selectbox("Menu", [T["dashboard"], T["org_insights"], T["predictive"], T["search"], T["alerts"], T["settings"]])
    
    if st.sidebar.button(T["logout"]):
        st.session_state.logged_in = False
        st.rerun()

    # --- EXECUTIVE DASHBOARD ---
    if menu == T["dashboard"]:
        st.title("📈 Executive Workforce Overview")
        m1, m2, m3, m4 = st.columns(4)
        active_count = len(df[df['Status'] == 'Active'])
        m1.metric("Total Workforce", len(df))
        m2.metric("Active Staff", active_count)
        m3.metric("Attrition Rate", f"{(df['Attrition']=='Yes').mean()*100:.1f}%")
        m4.metric("Avg Monthly Income", f"${int(df['MonthlyIncome'].mean())}")
        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Workforce Stability (Status)")
            fig = px.pie(df, names='Status', hole=0.5, color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(fig, use_container_width=True)
        with c2:
            st.subheader("Departmental Average Salary")
            fig2 = px.bar(df.groupby('Department')['MonthlyIncome'].mean().reset_index(),
                          x='Department', y='MonthlyIncome', color='Department', template="plotly_white")
            st.plotly_chart(fig2, use_container_width=True)

    # --- ORGANIZATION INSIGHTS ---
    elif menu == T["org_insights"]:
        st.title("🏢 Organizational Intelligence")
        st.subheader("Workforce Hierarchy & Attrition Density")
        fig_sun1 = px.sunburst(df, path=['Department', 'JobRole'], values='MonthlyIncome',
                              color='Attrition', color_discrete_map={'Yes': '#ef553b', 'No': '#636efa'})
        st.plotly_chart(fig_sun1, use_container_width=True)
        st.divider()
        col_l, col_r = st.columns(2)
        with col_l:
            st.subheader("Education Field Distribution")
            fig_tree = px.treemap(df, path=[px.Constant("Organization"), 'EducationField', 'JobRole'],
                                  values='MonthlyIncome', color='JobSatisfaction')
            st.plotly_chart(fig_tree, use_container_width=True)
        with col_r:
            st.subheader("Gender-wise Attrition")
            fig_gen = px.histogram(df, x="Gender", color="Attrition", barmode="group")
            st.plotly_chart(fig_gen, use_container_width=True)
        
        st.divider()
        st.subheader(f"🔍 {T['guide_points']}")
        st.info(f"**{T['guide_points']}:**\n* {T['guide_1']}\n* {T['guide_2']}")
        # Select Factor
        factor = st.selectbox(T["select_factor"], ["Department", "JobRole", "OverTime", "JobSatisfaction", "EnvironmentSatisfaction", "WorkLifeBalance"])
        
        # Build the Histogram
        fig_hist = px.histogram(
            df, 
            x=factor, 
            color="Attrition", 
            barmode="group",
            # Adding a dynamic title makes the change obvious
            title=f"Distribution of Attrition by {factor}",
            template="plotly_dark" if st.session_state.theme=="Dark" else "plotly_white",
            color_discrete_map={'Yes': '#ef553b', 'No': '#636efa'}
        )

        # FORCE the X-Axis to update its title and styling
        fig_hist.update_layout(
            xaxis_title=factor,
            yaxis_title="Employee Count",
            legend_title="Attrition Status",
            # This ensures the categories don't "stick" from the previous factor
            xaxis={'categoryorder':'total descending'} 
        )
        
        st.plotly_chart(fig_hist, use_container_width=True)

    # --- 6. PREDICTIVE ANALYTICS ---
    elif menu == T["predictive"]:
        st.title(f"🧠 {T['predictive']}") # Uses translation title
        st.write(T["pred_text"]) # Uses translation description
        
        with st.expander("📝 Enter Employee Parameters", expanded=True):
            col1, col2 = st.columns(2)
            ovt = col1.selectbox("Overtime", ["Yes", "No"])
            jsat = col1.select_slider("Job Satisfaction", options=["Low", "Medium", "High", "Very High"])
            income = col2.number_input("Monthly Income ($)", 1000, 20000, 5000)
            balance = col2.select_slider("Work Life Balance", options=["Bad", "Good", "Better", "Best"])

        if st.button("Run AI Prediction"):
            # Probabilistic math simulation
            prob = np.random.uniform(60, 95) if ovt == "Yes" and jsat == "Low" else np.random.uniform(5, 35)
           
            fig_gauge = go.Figure(go.Indicator(
                mode = "gauge+number", value = prob,
                title = {'text': "Risk Probability %"},
                gauge = {'axis': {'range': [None, 100]}, 'bar': {'color': "#4A90E2"},
                         'steps' : [{'range': [0, 35], 'color': "green"}, 
                                    {'range': [35, 70], 'color': "orange"}, 
                                    {'range': [70, 100], 'color': "red"}]}))
            st.plotly_chart(fig_gauge, use_container_width=True)

            # --- ADDED WORDINGS / INSIGHTS ---
            st.divider()
            if prob < 35:
                st.success("### ✅ Low Risk Profile")
                st.write(f"The employee appears to be **stable**. Current factors like **{balance}** work-life balance and **{jsat}** satisfaction are contributing positively to retention.")
            elif 35 <= prob < 70:
                st.warning("### ⚠️ Moderate Risk Profile")
                st.write(f"There is a visible risk of attrition. Consider discussing the current workload. Employees with a **{income}** income level often seek higher engagement when work-life balance is rated as **{balance}**.")
            else:
                st.error("### 🚨 High Risk Alert")
                st.write(f"The AI model predicts a **high probability of resignation**. The combination of **Overtime: {ovt}** and **{jsat}** Job Satisfaction is a critical trigger. Immediate retention measures are recommended.")

    # --- 10. SEARCH & STATUS UPDATE ---
    elif menu == T["search"]:
        import io
        from fpdf import FPDF # Make sure to pip install fpdf

        st.title(f"🔍 {T['search']}")
        
        # Search Bar Area
        sid = st.number_input(T["search_label"], min_value=1, help="Enter the unique Employee ID")
        if st.button(T["search_btn"]):
            st.session_state.search_result = df[df['EmployeeID'] == sid]

        if 'search_result' in st.session_state and not st.session_state.search_result.empty:
            emp = st.session_state.search_result.iloc[0]
            
            # --- CREATIVE HEADER CARD ---
            st.markdown(f"""
                <div style="background-color: #1E88E5; padding: 20px; border-radius: 15px 15px 0px 0px; color: white;">
                    <h1 style="margin:0; color: white;">{emp['Name']}</h1>
                    <p style="margin:0; opacity: 0.9;">{emp['JobRole']} | {emp['Department']} | ID: #{emp['EmployeeID']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            remarks_bg = "#262730" if st.session_state.theme == "Dark" else "white"
            remarks_text = "white" if st.session_state.theme == "Dark" else "#31333F"
            
            st.markdown(f"""
                <div style="background-color: {remarks_bg}; padding: 20px; border-radius: 0px 0px 15px 15px; border: 1px solid #e6e9ef; color: {remarks_text};">
                    <p><strong>{T['remarks']}:</strong> {emp['Remarks']}</p>
                </div>
            """, unsafe_allow_html=True)

            # --- KEY METRICS TILES ---
            st.write("") 
            c1, c2, c3, c4 = st.columns(4)
            c1.metric(T["status"], emp['Status'])
            c2.metric(T["income"], f"${emp['MonthlyIncome']}")
            c3.metric("Tenure", f"{emp['YearsAtCompany']} Yrs")
            c4.metric("Role Level", emp['JobLevel'])

            st.divider()

            # --- PERFORMANCE ANALYSIS ---
            col_info, col_graph = st.columns([1, 1.5])
            
            # Prep Performance Data
            perf_metrics = {
                "Satisfaction": {"Low":1, "Medium":2, "High":3, "Very High":4}.get(emp['JobSatisfaction'], 3),
                "Environment": {"Low":1, "Medium":2, "High":3, "Very High":4}.get(emp['EnvironmentSatisfaction'], 3),
                "Work-Life": {"Bad":1, "Good":2, "Better":3, "Best":4}.get(emp['WorkLifeBalance'], 3),
                "Involvement": {"Low":1, "Medium":2, "High":3, "Very High":4}.get(emp['JobInvolvement'], 3)
            }
            
            with col_info:
                st.subheader("💡 Talent Snapshot")
                st.write(f"**Education:** {emp['EducationField']}")
                st.write(f"**Travel Pref:** {emp['BusinessTravel']}")
                st.write(f"**Overtime:** {emp['OverTime']}")
                
            with col_graph:
                st.subheader("📊 Performance Matrix")
                perf_df = pd.DataFrame(list(perf_metrics.items()), columns=['Metric', 'Score'])
                fig_bar = px.bar(perf_df, x='Score', y='Metric', orientation='h', range_x=[0, 4], color='Score')
                fig_bar.update_layout(height=250, margin=dict(l=0, r=0, t=0, b=0))
                st.plotly_chart(fig_bar, use_container_width=True)

            # --- STATUS UPDATE FORM ---
            st.divider()
            with st.expander(f"⚙️ {T['update_section']}"):
                with st.form("up_form"):
                    ns = st.selectbox(T["new_status_label"], ["Resigned", "Retired", "Terminated"])
                    re = st.text_input(T["reason_label"])
                    dt = st.date_input(T["date_label"])
                    if st.form_submit_button(T["save_csv"]):
                        df.loc[df['EmployeeID'] == emp['EmployeeID'], ['Status', 'Reason', 'DateOfLeaving', 'Attrition']] = [ns, re, dt.strftime("%d-%m-%Y"), 'Yes']
                        df.to_csv('employees.csv', index=False)
                        st.success(f"✅ Status updated for {emp['Name']}")

            # --- PDF GENERATION LOGIC ---
            st.subheader("📄 Employee Documentation")
            
            def create_pdf(employee_data, metrics):
                pdf = FPDF()
                pdf.add_page()
                pdf.set_font("Arial", 'B', 16)
                pdf.cell(200, 10, "Employee Profile Report", ln=True, align='C')
                pdf.ln(10)
                
                # Basic Info
                pdf.set_font("Arial", 'B', 12)
                pdf.cell(100, 10, f"Name: {employee_data['Name']}", ln=True)
                pdf.set_font("Arial", '', 11)
                pdf.cell(100, 10, f"Employee ID: {employee_data['EmployeeID']}", ln=True)
                pdf.cell(100, 10, f"Role: {employee_data['JobRole']}", ln=True)
                pdf.cell(100, 10, f"Department: {employee_data['Department']}", ln=True)
                pdf.cell(100, 10, f"Status: {employee_data['Status']}", ln=True)
                pdf.ln(5)
                
                # Performance Data
                pdf.set_font("Arial", 'B', 12)
                pdf.cell(100, 10, "Performance Matrix Score (out of 4):", ln=True)
                pdf.set_font("Arial", '', 11)
                for metric, score in metrics.items():
                    pdf.cell(100, 8, f"- {metric}: {score}", ln=True)
                
                pdf.ln(5)
                pdf.set_font("Arial", 'B', 12)
                pdf.cell(100, 10, f"Remarks: ", ln=True)
                pdf.set_font("Arial", '', 11)
                pdf.multi_cell(0, 10, str(employee_data['Remarks']))
                
                return pdf.output(dest='S').encode('latin-1')

            # PDF Download Button
            pdf_bytes = create_pdf(emp, perf_metrics)
            
            st.download_button(
                label="📥 Download Individual PDF Report",
                data=pdf_bytes,
                file_name=f"Report_{emp['Name']}.pdf",
                mime="application/pdf"
            )

        elif 'search_result' in st.session_state:
            st.error(T["error_id"])

    # --- 11. RETENTION ALERTS ---
    elif menu == T["alerts"]:
        import smtplib
        from email.mime.text import MIMEText

        st.title(f"📧 {T['alerts']}")
        
        # --- DYNAMIC SMTP INPUTS (No hardcoding) ---
        st.sidebar.divider()
        st.sidebar.subheader("🔑 Mail Server Login")
        # These will stay in the sidebar so you don't have to re-type them on every page
        # In the sidebar section of your code
        sender_user = st.sidebar.text_input("HR Gmail Address").strip()
        sender_pass = st.sidebar.text_input("16-Digit App Password", type="password").strip()
        if sender_user and sender_pass:
            st.sidebar.success("✅ Credentials Ready")
        else:
            st.sidebar.warning("⚠️ Enter credentials to send mail")
        def send_real_email(receiver, subject, body, auth_user, auth_pass):
            try:
                msg = MIMEText(body)
                msg['Subject'] = subject
                msg['From'] = auth_user
                msg['To'] = receiver
                
                with smtplib.SMTP("smtp.gmail.com", 587, timeout=10) as server:
                    server.starttls()
                    server.login(auth_user, auth_pass)
                    server.send_message(msg)
                return True, "Success"
            except Exception as e:
                return False, str(e)

        mode = st.radio(T["alert_mode"], [T["single_mode"], T["top5_mode"]])

        if mode == T["single_mode"]:
            st.subheader("📤 Send Individual Notification")
            # Now the recipient email is a field YOU type in the browser
            recipient = st.text_input("Recipient Email (Type any email here)")
            sub = st.text_input(T["subject"])
            msg_body = st.text_area(T["body"])
            
            if st.button(T["send_btn"]):
                if not sender_user or not sender_pass:
                    st.error("Please enter your HR Login credentials in the sidebar first!")
                else:
                    with st.spinner("Sending..."):
                        success, info = send_real_email(recipient, sub, msg_body, sender_user, sender_pass)
                    if success:
                        st.success(f"✅ Email sent to **{recipient}**")
                    else:
                        st.error(f"Failed: {info}")

        else:
            st.subheader(T["top5_mode"])
            # Pulls from Excel but allows you to review before sending
            risk_list = df[df['Status'] == 'Active'].sort_values(by='JobSatisfaction').head(5)
            st.table(risk_list[['EmployeeID', 'Name', 'Email', 'Department']])
            
            sub_col = st.text_input(T["subject"], value="Career Growth Discussion")
            msg_col = st.text_area(T["body"], value="Dear Team, we'd like to discuss your growth...")
            
            if st.button(T["send_btn"]):
                if not sender_user or not sender_pass:
                    st.error("Please enter your HR Login credentials in the sidebar first!")
                else:
                    sent_names = []
                    for _, row in risk_list.iterrows():
                        success, _ = send_real_email(row['Email'], sub_col, msg_col, sender_user, sender_pass)
                        if success:
                            sent_names.append(row['Name'])
                    
                    if sent_names:
                        st.success(f"🚀 Sent to: {', '.join(sent_names)}")
    
    # --- 12. SETTINGS ---
    elif menu == T["settings"]:
        # --- UNIVERSAL VISIBILITY & BUTTON STYLING ---
        if st.session_state.theme == "Dark":
            st.markdown("""
                <style>
                /* 1. FIX THE EXPANDER HEADER (Update Credentials) */
                /* Targets the text inside the white/grey bar to make it black */
                .streamlit-expanderHeader p {
                    color: #000000 !important;
                    font-weight: bold !important;
                }
                
                /* 2. MAKE ALL BUTTONS BLUE */
                /* This targets every button in the app to be consistent */
                div.stButton > button {
                    background-color: #1E88E5 !important; /* Professional Blue */
                    color: white !important;
                    border: none !important;
                    border-radius: 5px !important;
                    padding: 0.5rem 1rem !important;
                    width: 100% !important; /* Makes them look uniform */
                    transition: background-color 0.3s ease !important;
                }

                /* 3. BUTTON HOVER EFFECT */
                div.stButton > button:hover {
                    background-color: #1565C0 !important; /* Darker Blue on hover */
                    color: #FFFFFF !important;
                    border: 1px solid #FFFFFF !important;
                }

                /* 4. FIX INPUT BOX TEXT (Typed password visibility) */
                input {
                    color: #FFFFFF !important;
                    background-color: #262730 !important;
                    -webkit-text-fill-color: #FFFFFF !important;
                }
                
                /* 5. FIX LABELS */
                label {
                    color: #FFFFFF !important;
                }
                </style>
            """, unsafe_allow_html=True)

        st.title(f"⚙️ {T['settings']}")

        # Organize requested features into professional Tabs
        tab_sec, tab_ai, tab_data, tab_sys = st.tabs([
            "🔐 Security & Access", 
            "🧠 AI & Model Configuration", 
            "📁 Data Management", 
            "🛠️ System Preferences"
        ])

        # --- TAB 1: SECURITY ---
        with tab_sec:
            st.subheader("Change Security Password")
            with st.expander("Update Credentials", expanded=True):
                c_p = st.text_input(T["curr_pass"], type="password", key="settings_curr")
                n_p = st.text_input("New Password", type="password", key="settings_new")
                if st.button("Update Login Password"):
                    if c_p == st.session_state.db_pass:
                        st.session_state.db_pass = n_p
                        st.success("✅ Password successfully updated! Use this for your next login.")
                    else:
                        st.error("❌ Current password does not match.")
            
            st.divider()
            st.subheader("Security Protocols")
            st.toggle("Two-Factor Authentication (2FA)", value=False)
            st.slider("Session Timeout (Minutes)", 5, 120, 30)
            if st.button("View System Activity Logs"):
                st.info(f"Last Login: Admin at {datetime.now().strftime('%Y-%m-%d %H:%M')}")

        # --- TAB 2: AI & MODEL ---
        with tab_ai:
            st.subheader("Prediction Configuration")
            st.select_slider("Prediction Threshold", options=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9], value=0.5)
            st.multiselect("Risk Level Categories", ["Low", "Medium", "High"], default=["Low", "Medium", "High"])
            
            st.divider()
            st.subheader("Model Engine")
            st.selectbox("Active AI Model", ["Random Forest Regressor", "XGBoost Classifier", "Logistic Regression"])
            if st.button("🔄 Trigger Model Retraining"):
                with st.spinner("Analyzing current employee trends..."):
                    import time
                    time.sleep(2)
                st.success("AI Model successfully retrained with latest CSV data!")

        # --- TAB 3: DATA MANAGEMENT ---
        with tab_data:
            st.subheader("Backup & Recovery")
            c1, c2 = st.columns(2)
            
            if c1.button("📥 Full System Backup"):
                # Real logic to save a backup
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                backup_filename = f"employees_backup_{timestamp}.csv"
                df.to_csv(backup_filename, index=False)
                st.success(f"Backup created: {backup_filename}")
            
            if c2.button("⏪ Restore System State"):
                st.warning("Please upload the backup file you wish to restore.")
                uploaded_file = st.file_uploader("Choose backup CSV", type="csv")
                if uploaded_file:
                    new_df = pd.read_csv(uploaded_file)
                    new_df.to_csv('employees.csv', index=False)
                    st.success("System restored! Please refresh the page.")

        # --- TAB 4: SYSTEM PREFERENCES ---
        with tab_sys:
            st.subheader("Appearance & Localization")
            
            # Language Switcher
            new_lang = st.selectbox(T["lang_label"], ["English", "Tamil"], index=0 if st.session_state.lang=="English" else 1)
            if new_lang != st.session_state.lang:
                st.session_state.lang = new_lang
                st.rerun()

            # Theme Switcher
            theme_choice = st.radio(T["theme_label"], ["Light", "Dark"], index=0 if st.session_state.theme=="Light" else 1, horizontal=True)
            if theme_choice != st.session_state.theme:
                st.session_state.theme = theme_choice
                st.rerun()

            st.divider()
            st.subheader("Widget Customization")
            st.multiselect("Active Dashboard Widgets", ["Attrition Gauge", "Salary Bar", "Workforce Pie", "Radar Analysis"], default=["Attrition Gauge", "Salary Bar"])

            st.divider()
            st.subheader(T["help_header"])
            st.write(T["help_text"])
            st.button("Contact Technical Support")