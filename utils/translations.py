import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()

TRANSLATIONS = {
    "English": {
        # Sidebar / Navigation
        "nav_title": "Device Advisor",
        "nav_subtitle": "AI · Gemini",
        "nav_header": "Navigation",
        "nav_home": "🏠  Home",
        "nav_recs": "💻  Recommendations",
        "nav_compare": "⚔️  Compare Devices",
        "nav_about": "ℹ️  About",
        "how_it_works": "How It Works",
        "step_1": "1 Select your career role",
        "step_2": "2 Set your budget & duration",
        "step_3": "3 Choose primary tasks",
        "step_4": "4 Get AI recommendations",
        "step_5": "5 Compare devices",
        "powered_by": "🤖 Powered By",
        "ai_settings": "AI Settings",
        "config_ai": "⚙️ Configure AI Provider",
        "provider": "Provider",
        "api_key_label": "API Key (BYOK)",
        "api_key_placeholder": "Optional (uses .env if blank)",
        "ollama_url": "Ollama Base URL",
        "ollama_model": "Ollama Model",

        # Home Page (app.py)
        "hero_badge": "Hackathon Project",
        "hero_title": "Career Based<br>Device Advisor AI",
        "hero_sub": "Find the perfect laptop based on your career goals and budget. Powered by Google Gemini for intelligent recommendations.",
        "hero_chip_ai": "AI-Powered",
        "hero_chip_pricing": "India Pricing (Rs.)",
        "hero_chip_laptops": "10+ Laptops",
        "hero_chip_future": "Future-Proof Score",
        
        "feat_1_title": "Role-Aware AI",
        "feat_1_desc": "Maps your career path to the right hardware specs",
        "feat_2_title": "Budget Matching",
        "feat_2_desc": "Finds the best laptops within your ₹ budget range",
        "feat_3_title": "Future-Proof Score",
        "feat_3_desc": "Rates long-term value so you invest with confidence",
        "feat_4_title": "Device Comparison",
        "feat_4_desc": "Side-by-side comparison with winner recommendation",
        
        "step_01_profile": "Step 01 — Profile Setup",
        "build_profile": "Build Your Career Profile",
        "career_role_label": "👤 Career Role",
        "usage_duration_label": "📅 Usage Duration",
        "usage_duration_sub": "How long will you use this device?",
        "budget_label": "💰 Budget (₹)",
        "budget_tier_entry": "Entry Level",
        "budget_tier_mid": "Mid Range",
        "budget_tier_upper": "Upper Mid",
        "budget_tier_premium": "Premium",
        "budget_tier_ultra": "Ultra Premium",
        
        "primary_tasks_label": "🎯 Primary Tasks",
        "primary_tasks_sub": "Select all tasks you'll use this laptop for",
        "selection_summary_label": "📋 Selection Summary",
        "summary_role": "Role:",
        "summary_budget": "Budget:",
        "summary_duration": "Duration:",
        "summary_tasks": "Tasks:",
        
        "btn_generate": "🚀  Generate Recommendations",
        "warning_select_task": "⚠️ Please select at least one task to get accurate recommendations.",
        "spinner_analyzing": "🤖 Analysing your requirements with {provider} AI…",
        "spinner_curating": "💻 Curating the best laptops for your budget…",
        "analysis_ready": "✅ Recommendations ready! Navigate to **Recommendations** page.",
        
        "quick_summary": "Quick Summary",
        "analysis_results": "Analysis Results",
        "future_proof_metric": "🎯 Future-Proof Score",
        "devices_found_metric": "💻 Devices Found",
        "usage_duration_metric": "📅 Usage Duration",
        "budget_metric": "💰 Budget",
        "footer_text": "Career Based Device Advisor AI &nbsp;·&nbsp; Hackathon 2025 &nbsp;·&nbsp; Powered by Google Gemini &nbsp;·&nbsp; Built with Streamlit",

        # Recommendations Page (recommendation.py)
        "recs_page_title": "Your Device Picks",
        "recs_guard_info": "👈 Please complete your career profile on the **Home** page first, then click **Generate Recommendations**.",
        "recs_banner_label": "AI Analysis Complete",
        "recs_banner_title": "💻 Your Recommendations",
        "recs_sec_a_eyebrow": "Section A",
        "recs_sec_a_title": "🧠 Recommended Specifications",
        "recs_ai_reasoning": "🤖 AI Reasoning",
        "recs_no_reasoning": "No reasoning available.",
        "recs_future_proof_lbl": "📈 Future-Proof Score",
        "recs_fp_excellent": "🟢 Excellent — Highly future-proof",
        "recs_fp_good": "🟡 Good — Solid for next few years",
        "recs_fp_moderate": "🔴 Moderate — Consider upgrading soon",
        "recs_sec_b_eyebrow": "Section B",
        "recs_sec_b_title": "🔥 Best Match For You",
        "recs_top_pick": "🏆 Top Recommended Pick",
        "recs_why_laptop": "Why This Laptop?",
        "recs_match_score": "Match Score",
        "recs_future_proof": "Future-Proof",
        "recs_price": "Price",
        "recs_sec_c_eyebrow": "Section C",
        "recs_sec_c_title": "💻 Top Recommended Devices",
        "recs_advantages": "Advantages",
        "recs_limitations": "Limitations",
        "recs_btn_compare": "⚔️  Compare These Devices",
        "recs_footer": "Career Device Advisor AI · Recommendations · Hackathon 2025",

        # Comparison Page (comparison.py)
        "comp_banner_label": "Data-Driven Analysis",
        "comp_banner_title": "⚔️ Device Comparison",
        "comp_banner_sub": "Select two laptops for a head-to-head breakdown with a winner verdict.",
        "comp_step1": "Step 01",
        "comp_select_title": "Select Laptops to Compare",
        "comp_laptop_a": "🔵 Laptop A",
        "comp_laptop_b": "⚪ Laptop B",
        "comp_warning_diff": "⚠️ Please select two different devices.",
        "comp_error_unavail": "Device data unavailable.",
        "comp_step2": "Step 02 — Head to Head",
        "comp_table_title": "📊 Comparison Table",
        "comp_wins_label": "Wins",
        "comp_categories": "📊 Categories Compared",
        "comp_step3": "Step 03 — Visual",
        "comp_score_title": "📈 Score Comparison",
        "comp_radar_title": "Capability Radar",
        "comp_breakdown_title": "Score Breakdown",
        "comp_step4": "Step 04 — Verdict",
        "comp_best_choice": "🏆 Best Overall Choice",
        "comp_winner_title": "🏆 Winner · Best Overall Choice",
        "comp_tie": "🤝 It's a tie — both devices are equally matched!",
        "comp_btn_home": "🏠  Back to Home",
        "comp_footer": "Career Device Advisor AI · Compare Devices · Hackathon 2025",

        # About Page (about.py)
        "about_banner_title": "ℹ️ About This Project",
        "about_banner_sub": "Career Based Device Advisor AI — Built for Innovation",
        "about_sec1_eyebrow": "Section 01",
        "about_overview_title": "📋 Project Overview",
        "about_overview_card1": "Career Based Device Advisor AI is an intelligent laptop recommendation system that uses Google Gemini AI to analyse your career profile and suggest the most suitable laptops within your budget.",
        "about_overview_card2": "Unlike generic recommendation engines, our system understands what you do — whether you're a Data Scientist running ML models, a Video Editor rendering 4K footage, or a College Student attending online classes — and maps those workloads directly to hardware requirements.",
        "about_overview_highlights": "Key Highlights",
        "about_overview_h1": "✅ AI-powered career-to-hardware mapping",
        "about_overview_h2": "✅ Real India market pricing in ₹ (Rupees)",
        "about_overview_h3": "✅ Future-proof scoring algorithm",
        "about_overview_h4": "✅ Side-by-side device comparison",
        "about_overview_h5": "✅ Built for Hackathon 2025",
        "about_sec2_eyebrow": "Section 02",
        "about_problem_title": "🎯 Problem Statement",
        "about_problem_p1": "Choosing the right laptop is overwhelming. With hundreds of models across a wide price range, most buyers rely on generic reviews that don't account for their specific career needs.",
        "about_problem_p2": "A Cybersecurity Engineer needs different specs than a Video Editor — yet most recommendation tools treat all buyers the same. Budget constraints in the Indian market (₹30K–₹2L) add another layer of complexity.",
        "about_problem_p3": "Our solution uses Gemini AI to bridge the gap between career requirements and hardware specifications, delivering personalised, budget-aware recommendations instantly.",
        "about_sec3_eyebrow": "Section 03",
        "about_features_title": "✨ Key Features",
        "about_sec4_eyebrow": "Section 04",
        "about_tech_title": "🛠️ Technologies Used",
        "about_sec5_eyebrow": "Section 05",
        "about_team_title": "👥 Team Information",
        "about_try_now": "🚀  Try the Advisor Now",
        "about_footer": "Career Device Advisor AI · About · Hackathon 2025 · Powered by Google Gemini",
        
        # List items - Career Roles
        "role_Software Developer": "💻 Software Developer",
        "role_AI Engineer": "🤖 AI Engineer",
        "role_Data Scientist": "📊 Data Scientist",
        "role_Cybersecurity Engineer": "🔐 Cybersecurity Engineer",
        "role_Video Editor": "🎬 Video Editor",
        "role_College Student": "🎓 College Student",
        
        # List items - Tasks
        "task_Coding": "Coding",
        "task_AI/ML": "AI/ML",
        "task_Gaming": "Gaming",
        "task_Video Editing": "Video Editing",
        "task_Android Development": "Android Development",
        "task_Office Work": "Office Work",
        
        # List items - Durations
        "dur_1 Year": "1 Year",
        "dur_2 Years": "2 Years",
        "dur_3 Years": "3 Years",
        "dur_4 Years": "4 Years",
        "dur_5 Years": "5 Years",
        
        # Fields
        "CPU": "CPU",
        "RAM": "RAM",
        "Storage": "Storage",
        "GPU": "GPU",
        "Display": "Display",
        "Battery": "Battery",
        "Weight": "Weight",
        "OS": "OS",
        "Price": "Price",
        "Match Score": "Match Score",
        "Future-Proof": "Future-Proof",
        "dim_performance": "Performance",
        "dim_portability": "Portability",
        "dim_value": "Value",
        
        # About Features
        "about_f1_title": "Career-Aware AI",
        "about_f1_desc": "Maps your specific career role to hardware requirements using Gemini",
        "about_f2_title": "India Budget Matching",
        "about_f2_desc": "Covers the full ₹30,000–₹2,00,000 Indian laptop market",
        "about_f3_title": "Future-Proof Scoring",
        "about_f3_desc": "Scores each laptop's longevity for your usage duration",
        "about_f4_title": "Spec Recommendation",
        "about_f4_desc": "Generates ideal CPU/RAM/GPU/Storage specs for your profile",
        "about_f5_title": "Device Comparison",
        "about_f5_desc": "Head-to-head comparison table with radar charts and winner verdict",
        "about_f6_title": "Gemini Integration",
        "about_f6_desc": "Powered by Google Gemini API for intelligent AI reasoning",
        "about_f7_title": "Visual Analytics",
        "about_f7_desc": "Interactive Plotly charts for capability profiles and scores",
        "about_f8_title": "Instant Results",
        "about_f8_desc": "Real-time analysis with mock fallback for offline demos",
        
        # About Team
        "about_team1_role": "Streamlit UI Developer",
        "about_team1_desc": "Built the frontend, navigation, and CSS design system",
        "about_team2_role": "AI Engineer",
        "about_team2_desc": "Integrated Gemini API and built analyze_requirements()",
        "about_team3_role": "Recommendation Engine",
        "about_team3_desc": "Developed recommend_devices() and laptop database",
        "about_team4_role": "Data & Testing",
        "about_team4_desc": "Managed datasets, testing, and future-proof scoring",
        "tech_streamlit": "Streamlit",
        "tech_streamlit_desc": "Web App Framework",
        "tech_python": "Python 3.11",
        "tech_python_desc": "Core Language",
        "tech_gemini": "Google Gemini",
        "tech_gemini_desc": "AI Engine",
        "tech_pandas": "Pandas",
        "tech_pandas_desc": "Data Handling",
        "tech_plotly": "Plotly",
        "tech_plotly_desc": "Visualizations",
        "tech_css": "Custom CSS",
        "tech_css_desc": "UI Design",
        "about_team1_name": "Team Member 1",
        "about_team2_name": "Team Member 2",
        "about_team3_name": "Team Member 3",
        "about_team4_name": "Team Member 4",
        "mock_cpu": "Intel Core i5/i7 or AMD Ryzen 5/7",
        "mock_ram": "16 GB DDR4/DDR5",
        "mock_storage": "512 GB NVMe SSD",
        "mock_gpu": "Dedicated GPU preferred",
        "mock_display": "15.6\" FHD IPS 120Hz+",
        "mock_battery": "6+ hours",
        "mock_weight": "Under 2.5 kg",
        "mock_os": "Windows 11 Home",
        "mock_reasoning": "Based on your profile as a {role} with a budget of {budget}, these specs will handle {tasks} efficiently while remaining future-proof for {duration}."
    },
    "Hindi": {
        # Sidebar / Navigation
        "nav_title": "डिवाइस सलाहकार",
        "nav_subtitle": "एआई · जेमिनी",
        "nav_header": "नेविगेशन",
        "nav_home": "🏠 होम (Home)",
        "nav_recs": "💻 सिफारिशें (Recommendations)",
        "nav_compare": "⚔️ उपकरणों की तुलना करें (Compare)",
        "nav_about": "ℹ️ हमारे बारे में (About)",
        "how_it_works": "यह कैसे काम करता है",
        "step_1": "1 अपनी करियर भूमिका चुनें",
        "step_2": "2 अपना बजट और अवधि निर्धारित करें",
        "step_3": "3 प्राथमिक कार्य चुनें",
        "step_4": "4 एआई सिफारिशें प्राप्त करें",
        "step_5": "5 उपकरणों की तुलना करें",
        "powered_by": "🤖 इसके द्वारा संचालित",
        "ai_settings": "एआई सेटिंग्स",
        "config_ai": "⚙️ एआई प्रदाता कॉन्फ़िगर करें",
        "provider": "प्रदाता (Provider)",
        "api_key_label": "एपीआई कुंजी (API Key)",
        "api_key_placeholder": "वैकल्पिक (रिक्त होने पर .env उपयोग करेगा)",
        "ollama_url": "ओलामा बेस URL",
        "ollama_model": "ओलामा मॉडल",

        # Home Page (app.py)
        "hero_badge": "🚀 हैकाथॉन 2025 प्रोजेक्ट",
        "hero_title": "करियर आधारित<br>डिवाइस सलाहकार एआई",
        "hero_sub": "अपने करियर लक्ष्यों और बजट के आधार पर सही लैपटॉप खोजें। बुद्धिमान सिफारिशों के लिए Google Gemini द्वारा संचालित।",
        "hero_chip_ai": "एआई-संचालित",
        "hero_chip_pricing": "भारतीय मूल्य (₹)",
        "hero_chip_laptops": "10+ लैपटॉप",
        "hero_chip_future": "भविष्य-सुरक्षित स्कोर",
        
        "feat_1_title": "करियर-जागरूक एआई",
        "feat_1_desc": "आपके करियर पथ को सही हार्डवेयर विशिष्टताओं से जोड़ता है",
        "feat_2_title": "बजट मिलान",
        "feat_2_desc": "आपके ₹ बजट सीमा के भीतर सर्वश्रेष्ठ लैपटॉप ढूंढता है",
        "feat_3_title": "भविष्य-सुरक्षित स्कोर",
        "feat_3_desc": "दीर्घकालिक मूल्य को मापता है ताकि आप विश्वास के साथ निवेश कर सकें",
        "feat_4_title": "उपकरण तुलना",
        "feat_4_desc": "विजेता सिफारिश के साथ अगल-बगल तुलना",
        
        "step_01_profile": "चरण 01 — प्रोफ़ाइल सेटअप",
        "build_profile": "अपना करियर प्रोफ़ाइल बनाएं",
        "career_role_label": "👤 करियर भूमिका",
        "usage_duration_label": "📅 उपयोग की अवधि",
        "usage_duration_sub": "आप इस डिवाइस का उपयोग कब तक करेंगे?",
        "budget_label": "💰 बजट (₹)",
        "budget_tier_entry": "प्रवेश स्तर (Entry Level)",
        "budget_tier_mid": "मध्यम श्रेणी (Mid Range)",
        "budget_tier_upper": "उच्च मध्यम (Upper Mid)",
        "budget_tier_premium": "प्रीमियम (Premium)",
        "budget_tier_ultra": "अल्ट्रा प्रीमियम (Ultra Premium)",
        
        "primary_tasks_label": "🎯 प्राथमिक कार्य",
        "primary_tasks_sub": "उन सभी कार्यों का चयन करें जिनके लिए आप इस लैपटॉप का उपयोग करेंगे",
        "selection_summary_label": "📋 चयन सारांश",
        "summary_role": "भूमिका:",
        "summary_budget": "बजट:",
        "summary_duration": "अवधि:",
        "summary_tasks": "कार्य:",
        
        "btn_generate": "🚀 सिफारिशें उत्पन्न करें",
        "warning_select_task": "⚠️ सटीक सिफारिशें प्राप्त करने के लिए कृपया कम से कम एक कार्य चुनें।",
        "spinner_analyzing": "🤖 {provider} एआई के साथ आपकी आवश्यकताओं का विश्लेषण किया जा रहा है...",
        "spinner_curating": "💻 आपके बजट के लिए सर्वोत्तम लैपटॉप तैयार किए जा रहे हैं...",
        "analysis_ready": "✅ सिफारिशें तैयार हैं! **सिफारिशें** पृष्ठ पर जाएं।",
        
        "quick_summary": "त्वरित सारांश",
        "analysis_results": "विश्लेषण परिणाम",
        "future_proof_metric": "🎯 भविष्य-सुरक्षित स्कोर",
        "devices_found_metric": "💻 पाए गए उपकरण",
        "usage_duration_metric": "📅 उपयोग की अवधि",
        "budget_metric": "💰 बजट",
        "footer_text": "करियर आधारित डिवाइस सलाहकार एआई &nbsp;·&nbsp; हैकाथॉन 2025 &nbsp;·&nbsp; Google Gemini द्वारा संचालित &nbsp;·&nbsp; Streamlit के साथ निर्मित",

        # Recommendations Page (recommendation.py)
        "recs_page_title": "आपके डिवाइस विकल्प",
        "recs_guard_info": "👈 कृपया पहले **होम** पृष्ठ पर अपना करियर प्रोफ़ाइल पूरा करें, फिर **सिफारिशें उत्पन्न करें** पर क्लिक करें।",
        "recs_banner_label": "एआई विश्लेषण पूर्ण",
        "recs_banner_title": "💻 आपकी सिफारिशें",
        "recs_sec_a_eyebrow": "अनुभाग ए",
        "recs_sec_a_title": "🧠 अनुशंसित विशिष्टताएं",
        "recs_ai_reasoning": "🤖 एआई तर्क (AI Reasoning)",
        "recs_no_reasoning": "कोई तर्क उपलब्ध नहीं है।",
        "recs_future_proof_lbl": "📈 भविष्य-सुरक्षित स्कोर",
        "recs_fp_excellent": "🟢 उत्कृष्ट — अत्यधिक भविष्य-सुरक्षित",
        "recs_fp_good": "🟡 अच्छा — अगले कुछ वर्षों के लिए ठोस",
        "recs_fp_moderate": "🔴 मध्यम — जल्द ही अपग्रेड करने पर विचार करें",
        "recs_sec_b_eyebrow": "अनुभाग बी",
        "recs_sec_b_title": "🔥 आपके लिए सर्वश्रेष्ठ मेल",
        "recs_top_pick": "🏆 शीर्ष अनुशंसित विकल्प",
        "recs_why_laptop": "यह लैपटॉप क्यों?",
        "recs_match_score": "मैच स्कोर",
        "recs_future_proof": "भविष्य-सुरक्षित",
        "recs_price": "कीमत",
        "recs_sec_c_eyebrow": "अनुभाग सी",
        "recs_sec_c_title": "💻 शीर्ष अनुशंसित उपकरण",
        "recs_advantages": "फायदे",
        "recs_limitations": "सीमाएं",
        "recs_btn_compare": "⚔️ इन उपकरणों की तुलना करें",
        "recs_footer": "करियर डिवाइस सलाहकार एआई · सिफारिशें · हैकाथॉन 2025",

        # Comparison Page (comparison.py)
        "comp_banner_label": "डेटा-संचालित विश्लेषण",
        "comp_banner_title": "⚔️ उपकरणों की तुलना",
        "comp_banner_sub": "विजेता के फैसले के साथ दो लैपटॉप की आपस में तुलना करें।",
        "comp_step1": "चरण 01",
        "comp_select_title": "तुलना करने के लिए लैपटॉप चुनें",
        "comp_laptop_a": "🔵 लैपटॉप ए (Laptop A)",
        "comp_laptop_b": "⚪ लैपटॉप बी (Laptop B)",
        "comp_warning_diff": "⚠️ कृपया दो अलग-अलग उपकरण चुनें।",
        "comp_error_unavail": "उपकरण डेटा अनुपलब्ध है।",
        "comp_step2": "चरण 02 — आमने-सामने",
        "comp_table_title": "📊 तुलना तालिका",
        "comp_wins_label": "जीत",
        "comp_categories": "📊 श्रेणियों की तुलना की गई",
        "comp_step3": "चरण 03 — विजुअल",
        "comp_score_title": "📈 स्कोर की तुलना",
        "comp_radar_title": "क्षमता रडार",
        "comp_breakdown_title": "स्कोर विवरण",
        "comp_step4": "चरण 04 — निर्णय",
        "comp_best_choice": "🏆 सर्वश्रेष्ठ समग्र विकल्प",
        "comp_winner_title": "🏆 विजेता · सर्वश्रेष्ठ समग्र विकल्प",
        "comp_tie": "🤝 मुकाबला टाई रहा — दोनों उपकरण समान रूप से मेल खाते हैं!",
        "comp_btn_home": "🏠 मुख्य पृष्ठ पर वापस जाएं",
        "comp_footer": "करियर डिवाइस सलाहकार एआई · उपकरण तुलना · हैकाथॉन 2025",

        # About Page (about.py)
        "about_banner_title": "ℹ️ इस परियोजना के बारे में",
        "about_banner_sub": "करियर आधारित डिवाइस सलाहकार एआई — नवाचार के लिए निर्मित",
        "about_sec1_eyebrow": "अनुभाग 01",
        "about_overview_title": "📋 परियोजना अवलोकन",
        "about_overview_card1": "करियर आधारित डिवाइस सलाहकार एआई एक बुद्धिमान लैपटॉप सिफारिश प्रणाली है जो आपके करियर प्रोफ़ाइल का विश्लेषण करने और आपके बजट के भीतर सबसे उपयुक्त लैपटॉप का सुझाव देने के लिए Google Gemini AI का उपयोग करती है।",
        "about_overview_card2": "सामान्य सिफारिश इंजनों के विपरीत, हमारा सिस्टम यह समझता है कि आप क्या करते हैं — चाहे आप एमएल मॉडल चलाने वाले डेटा साइंटिस्ट हों, 4के फुटेज रेंडर करने वाले वीडियो एडिटर हों, या ऑनलाइन कक्षाओं में भाग लेने वाले कॉलेज के छात्र हों — और उन कार्यभारों को सीधे हार्डवेयर आवश्यकताओं से जोड़ता है।",
        "about_overview_highlights": "मुख्य विशेषताएं",
        "about_overview_h1": "✅ एआई-संचालित करियर-टू-हार्डवेयर मैपिंग",
        "about_overview_h2": "✅ भारतीय बाजार में वास्तविक मूल्य ₹ (रुपये) में",
        "about_overview_h3": "✅ भविष्य-सुरक्षित स्कोरिंग एल्गोरिदम",
        "about_overview_h4": "✅ उपकरणों की अगल-बगल तुलना",
        "about_overview_h5": "✅ हैकाथॉन 2025 के लिए निर्मित",
        "about_sec2_eyebrow": "अनुभाग 02",
        "about_problem_title": "🎯 समस्या विवरण",
        "about_problem_p1": "सही लैपटॉप चुनना काफी कठिन है। एक विस्तृत मूल्य सीमा में सैकड़ों मॉडलों के साथ, अधिकांश खरीदार सामान्य समीक्षाओं पर भरोसा करते हैं जो उनकी विशिष्ट करियर आवश्यकताओं को ध्यान में नहीं रखते हैं।",
        "about_problem_p2": "एक साइबर सुरक्षा इंजीनियर को वीडियो संपादक की तुलना में अलग विनिर्देशों की आवश्यकता होती है — फिर भी अधिकांश सिफारिश उपकरण सभी खरीदारों के साथ एक जैसा व्यवहार करते हैं। भारतीय बाजार में बजट की सीमाएं (₹30K-₹2L) जटिलता की एक और परत जोड़ती हैं।",
        "about_problem_p3": "हमारा समाधान करियर की आवश्यकताओं और हार्डवेयर विनिर्देशों के बीच की खाई को पाटने के लिए जेमिनी एआई का उपयोग करता है, जिससे तुरंत व्यक्तिगत और बजट-सचेत सिफारिशें मिलती हैं।",
        "about_sec3_eyebrow": "अनुभाग 03",
        "about_features_title": "✨ मुख्य विशेषताएं",
        "about_sec4_eyebrow": "Section 04",
        "about_tech_title": "🛠️ प्रयुक्त तकनीकें",
        "about_sec5_eyebrow": "Section 05",
        "about_team_title": "👥 टीम की जानकारी",
        "about_try_now": "🚀 अभी एडवाइजर आजमाएं",
        "about_footer": "करियर डिवाइस सलाहकार एआई · परिचय · हैकाथॉन 2025 · Google Gemini द्वारा संचालित",
        
        # List items - Career Roles
        "role_Software Developer": "💻 सॉफ्टवेयर डेवलपर",
        "role_AI Engineer": "🤖 एआई इंजीनियर",
        "role_Data Scientist": "📊 डेटा साइंटिस्ट",
        "role_Cybersecurity Engineer": "🔐 साइबर सुरक्षा इंजीनियर",
        "role_Video Editor": "🎬 वीडियो संपादक",
        "role_College Student": "🎓 कॉलेज छात्र",
        
        # List items - Tasks
        "task_Coding": "कोडिंग",
        "task_AI/ML": "एआई/एमएल",
        "task_Gaming": "गेमिंग",
        "task_Video Editing": "वीडियो संपादन",
        "task_Android Development": "एंड्रॉइड विकास",
        "task_Office Work": "कार्यालय कार्य",
        
        # List items - Durations
        "dur_1 Year": "1 वर्ष",
        "dur_2 Years": "2 वर्ष",
        "dur_3 Years": "3 वर्ष",
        "dur_4 Years": "4 वर्ष",
        "dur_5 Years": "5 वर्ष",
        
        # Fields
        "CPU": "सीपीयू (CPU)",
        "RAM": "रैम (RAM)",
        "Storage": "स्टोरेज (Storage)",
        "GPU": "जीपीयू (GPU)",
        "Display": "डिस्प्ले (Display)",
        "Battery": "बैटरी (Battery)",
        "Weight": "वजन (Weight)",
        "OS": "ओएस (OS)",
        "Price": "कीमत (Price)",
        "Match Score": "मैच स्कोर (Match Score)",
        "Future-Proof": "भविष्य-सुरक्षित (Future-Proof)",
        "dim_performance": "प्रदर्शन (Performance)",
        "dim_portability": "सुवाह्यता (Portability)",
        "dim_value": "मूल्य (Value)",
        
        # About Features
        "about_f1_title": "करियर-जागरूक एआई",
        "about_f1_desc": "जेमिनी का उपयोग करके आपकी विशिष्ट करियर भूमिका को हार्डवेयर आवश्यकताओं से जोड़ता है",
        "about_f2_title": "भारतीय बजट मिलान",
        "about_f2_desc": "पूर्ण ₹30,000–₹2,00,000 भारतीय लैपटॉप बाजार को कवर करता है",
        "about_f3_title": "भविष्य-सुरक्षित स्कोरिंग",
        "about_f3_desc": "आपके उपयोग की अवधि के लिए प्रत्येक लैपटॉप की दीर्घायु को स्कोर करता है",
        "about_f4_title": "विशिष्टता सिफारिश",
        "about_f4_desc": "आपके प्रोफ़ाइल के लिए आदर्श सीपीयू/रैम/जीपीयू/स्टोरेज विनिर्देश उत्पन्न करता है",
        "about_f5_title": "उपकरण तुलना",
        "about_f5_desc": "रडार चार्ट और विजेता निर्णय के साथ आमने-सामने तुलना तालिका",
        "about_f6_title": "जेमिनी एकीकरण",
        "about_f6_desc": "बुद्धिमान एआई तर्क के लिए Google Gemini API द्वारा संचालित",
        "about_f7_title": "दृश्य विश्लेषिकी",
        "about_f7_desc": "क्षमता प्रोफाइल और स्कोर के लिए इंटरैक्टिव Plotly चार्ट",
        "about_f8_title": "त्वरित परिणाम",
        "about_f8_desc": "ऑफ़लाइन डेमो के लिए मॉक फ़ॉलबैक के साथ वास्तविक समय विश्लेषण",
        
        # About Team
        "about_team1_role": "Streamlit UI डेवलपर",
        "about_team1_desc": "प्रारूप, नेविगेशन और सीएसएस डिज़ाइन सिस्टम का निर्माण किया",
        "about_team2_role": "एआई इंजीनियर",
        "about_team2_desc": "जेमिनी एपीआई को एकीकृत किया और analyze_requirements() बनाया",
        "about_team3_role": "सिफारिश इंजन",
        "about_team3_desc": "recommend_devices() और लैपटॉप डेटाबेस विकसित किया",
        "about_team4_role": "डेटा और परीक्षण",
        "about_team4_desc": "डेटासेट, परीक्षण और भविष्य-सुरक्षित स्कोरिंग का प्रबंधन किया",
        "tech_streamlit": "Streamlit",
        "tech_streamlit_desc": "वेब ऐप फ्रेमवर्क",
        "tech_python": "Python 3.11",
        "tech_python_desc": "मुख्य प्रोग्रामिंग भाषा",
        "tech_gemini": "Google Gemini",
        "tech_gemini_desc": "एआई इंजन",
        "tech_pandas": "Pandas",
        "tech_pandas_desc": "डेटा प्रबंधन",
        "tech_plotly": "Plotly",
        "tech_plotly_desc": "डेटा विज़ुअलाइज़ेशन",
        "tech_css": "Custom CSS",
        "tech_css_desc": "यूआई डिज़ाइन",
        "about_team1_name": "टीम सदस्य 1",
        "about_team2_name": "टीम सदस्य 2",
        "about_team3_name": "टीम सदस्य 3",
        "about_team4_name": "टीम सदस्य 4",
        "mock_cpu": "इंटेल कोर i5/i7 या एएमडी रायजन 5/7 (Intel Core i5/i7 or AMD Ryzen 5/7)",
        "mock_ram": "16 जीबी DDR4/DDR5",
        "mock_storage": "512 जीबी एनवीएमई एसएसडी (512 GB NVMe SSD)",
        "mock_gpu": "समर्पित जीपीयू को प्राथमिकता (Dedicated GPU preferred)",
        "mock_display": "15.6 इंच एफएचडी आईपीएस 120हर्ट्ज+ (15.6\" FHD IPS 120Hz+)",
        "mock_battery": "6+ घंटे",
        "mock_weight": "2.5 किग्रा से कम",
        "mock_os": "विंडोज 11 होम (Windows 11 Home)",
        "mock_reasoning": "{role} के रूप में आपकी प्रोफ़ाइल और {budget} के बजट के आधार पर, ये विनिर्देश {duration} के लिए भविष्य-सुरक्षित रहते हुए {tasks} को कुशलतापूर्वक संभालेंगे।"
    },
    "Telugu": {
        # Sidebar / Navigation
        "nav_title": "పరికర సలహాదారు",
        "nav_subtitle": "AI · జెమిని",
        "nav_header": "నావిగేషన్",
        "nav_home": "🏠 హోమ్ (Home)",
        "nav_recs": "💻 సిఫార్సులు (Recommendations)",
        "nav_compare": "⚔️ పరికరాలను పోల్చండి (Compare)",
        "nav_about": "ℹ️ పరిచయం (About)",
        "how_it_works": "ఇది ఎలా పనిచేస్తుంది",
        "step_1": "1 మీ కెరీర్ పాత్రను ఎంచుకోండి",
        "step_2": "2 మీ బడ్జెట్ మరియు సమయాన్ని సెట్ చేయండి",
        "step_3": "3 ప్రాథమిక పనులను ఎంచుకోండి",
        "step_4": "4 AI సిఫార్సులను పొందండి",
        "step_5": "5 పరికరాలను పోల్చండి",
        "powered_by": "🤖 దీనితో పనిచేస్తుంది",
        "ai_settings": "AI సెట్టింగ్‌లు",
        "config_ai": "⚙️ AI ప్రొవైడర్‌ను కాన్ఫిగర్ చేయండి",
        "provider": "ప్రొవైడర్ (Provider)",
        "api_key_label": "API కీ (API Key)",
        "api_key_placeholder": "ఆప్షనల్ (ఖాళీగా ఉంటే .env ఉపయోగిస్తుంది)",
        "ollama_url": "ఒల్లామా బేస్ URL",
        "ollama_model": "ఒల్లామా మోడల్",

        # Home Page (app.py)
        "hero_badge": "🚀 హ్యాకథాన్ 2025 ప్రాజెక్ట్",
        "hero_title": "కెరీర్ ఆధారిత<br>డివైస్ అడ్వైజర్ AI",
        "hero_sub": "మీ కెరీర్ లక్ష్యాలు మరియు బడ్జెట్ ఆధారంగా సరైన ల్యాప్‌టాప్‌ను కనుగొనండి. తెలివైన సిఫార్సుల కోసం గూగుల్ జెమిని ద్వారా శక్తిని పొందింది.",
        "hero_chip_ai": "AI-శక్తితో",
        "hero_chip_pricing": "భారతీయ ధరలు (₹)",
        "hero_chip_laptops": "10+ ల్యాప్‌టాప్‌లు",
        "hero_chip_future": "ఫ్యూచర్-ప్రూఫ్ స్కోర్",
        
        "feat_1_title": "కెరీర్-అవేర్ AI",
        "feat_1_desc": "మీ కెరీర్ మార్గాన్ని సరైన హార్డ్‌വേర్ స్పెసిఫికేషన్‌లకు మ్యాప్ చేస్తుంది",
        "feat_2_title": "బడ్జెట్ మ్యాచింగ్",
        "feat_2_desc": "మీ ₹ బడ్జెట్ పరిధిలో ఉత్తమ ల్యాప్‌టాప్‌లను కనుగొంటుంది",
        "feat_3_title": "ఫ్యూచర్-ప్రూఫ్ స్కోర్",
        "feat_3_desc": "దీర్ఘకాలిక విలువను రేట్ చేస్తుంది, తద్వారా మీరు నమ్మకంతో పెట్టుబడి పెట్టవచ్చు",
        "feat_4_title": "పరికరాల పోలిక",
        "feat_4_desc": "విజేత సిఫార్సుతో పక్కపక్కనే పోలిక",
        
        "step_01_profile": "స్టెప్ 01 — ప్రొఫైల్ సెటప్",
        "build_profile": "మీ కెరీర్ ప్రొఫైల్‌ను రూపొందించండి",
        "career_role_label": "👤 కెరీర్ పాత్ర",
        "usage_duration_label": "📅 వినియోగ సమయం",
        "usage_duration_sub": "మీరు ఈ పరికరాన్ని ఎంతకాలం ఉపయోగిస్తారు?",
        "budget_label": "💰 బడ్జెట్ (₹)",
        "budget_tier_entry": "ఎంట్రీ లెవెల్ (Entry Level)",
        "budget_tier_mid": "మిడ్ రేంజ్ (Mid Range)",
        "budget_tier_upper": "అప్పర్ మిడ్ (Upper Mid)",
        "budget_tier_premium": "ప్రీమియం (Premium)",
        "budget_tier_ultra": "అల్ట్రా ప్రీమియం (Ultra Premium)",
        
        "primary_tasks_label": "🎯 ప్రాథమిక పనులు",
        "primary_tasks_sub": "మీరు ఈ ల్యాప్‌టాప్‌ను ఉపయోగించే అన్ని పనులను ఎంచుకోండి",
        "selection_summary_label": "📋 ఎంపిక సారాంశం",
        "summary_role": "పాత్ర:",
        "summary_budget": "బడ్జెట్:",
        "summary_duration": "వినియోగ సమయం:",
        "summary_tasks": "పనులు:",
        
        "btn_generate": "🚀 సిఫార్సులను సృష్టించండి",
        "warning_select_task": "⚠️ ఖచ్చితమైన సిఫార్సులను పొందడానికి దయచేసి కనీసం ఒక పనిని ఎంచుకోండి.",
        "spinner_analyzing": "🤖 {provider} AIతో మీ అవసరాలను విశ్లేషిస్తోంది...",
        "spinner_curating": "💻 మీ బడ్జెట్ కోసం ఉత్తమ ల్యాప్‌టాప్‌లను సేకరిస్తోంది...",
        "analysis_ready": "✅ సిఫార్సులు సిద్ధంగా ఉన్నాయి! **సిఫార్సులు** పేజీకి వెళ్లండి.",
        
        "quick_summary": "త్వరిత సారాంశం",
        "analysis_results": "విశ్లేషణ ఫలితాలు",
        "future_proof_metric": "🎯 ఫ్యూచర్-ప్రూఫ్ స్కోర్",
        "devices_found_metric": "💻 కనుగొనబడిన పరికరాలు",
        "usage_duration_metric": "📅 వినియోగ సమయం",
        "budget_metric": "💰 బడ్జెట్",
        "footer_text": "కెరీర్ ఆధారిత డివైస్ అడ్వైజర్ AI &nbsp;·&nbsp; హ్యాకథాన్ 2025 &nbsp;·&nbsp; గూగుల్ జెమిని ద్వారా శక్తిని పొందింది &nbsp;·&nbsp; Streamlit తో నిర్మించబడింది",

        # Recommendations Page (recommendation.py)
        "recs_page_title": "మీ పరికర ఎంపికలు",
        "recs_guard_info": "👈 దయచేసి మొదట **హోమ్** పేజీలో మీ కెరీర్ ప్రొఫైల్‌ను పూర్తి చేసి, ఆపై **సిఫార్సులను సృష్టించండి** క్లిక్ చేయండి.",
        "recs_banner_label": "AI విశ్లేషణ పూర్తయింది",
        "recs_banner_title": "💻 మీ సిఫార్సులు",
        "recs_sec_a_eyebrow": "విభాగం A",
        "recs_sec_a_title": "🧠 సిఫార్సు చేయబడిన స్పెసిఫికేషన్లు",
        "recs_ai_reasoning": "🤖 AI విశ్లేషణ వివరణ (AI Reasoning)",
        "recs_no_reasoning": "ఎటువంటి వివరణ అందుబాటులో లేదు.",
        "recs_future_proof_lbl": "📈 ఫ్యూచర్-ప్రూఫ్ స్కోర్",
        "recs_fp_excellent": "🟢 అద్భుతమైనది — అత్యంత భవిష్యత్-రక్షితమైనది",
        "recs_fp_good": "🟡 మంచిది — రాబోయే కొన్ని సంవత్సరాల వరకు బాగుంటుంది",
        "recs_fp_moderate": "🔴 మోడరేట్ — త్వరలో అప్‌గ్రేడ్ చేయడం గురించి ఆలోచించండి",
        "recs_sec_b_eyebrow": "విభాగం B",
        "recs_sec_b_title": "🔥 మీ కోసం ఉత్తమ సరిపోలిక",
        "recs_top_pick": "🏆 టాప్ సిఫార్సు చేయబడిన ఎంపిక",
        "recs_why_laptop": "ఈ ల్యాప్‌టాప్ ఎందుకు?",
        "recs_match_score": "మ్యాచ్ స్కోర్",
        "recs_future_proof": "ఫ్యూచర్-ప్రూఫ్",
        "recs_price": "ధర",
        "recs_sec_c_eyebrow": "విభాగం C",
        "recs_sec_c_title": "💻 టాప్ సిఫార్సు చేయబడిన పరికరాలు",
        "recs_advantages": "ప్రయోజనాలు",
        "recs_limitations": "పరిమితులు",
        "recs_btn_compare": "⚔️ ఈ పరికరాలను పోల్చండి",
        "recs_footer": "కెరీర్ డివైస్ అడ్వైజర్ AI · సిఫార్సులు · హ్యాకథాన్ 2025",

        # Comparison Page (comparison.py)
        "comp_banner_label": "డేటా ఆధారిత విశ్లేషణ",
        "comp_banner_title": "⚔️ పరికరాల పోలిక",
        "comp_banner_sub": "విజేత నిర్ణయంతో రెండు ల్యాప్‌టాప్‌లను పక్కపక్కనే సరిపోల్చండి.",
        "comp_step1": "స్టెప్ 01",
        "comp_select_title": "పోల్చడానికి ల్యాప్‌టాప్‌లను ఎంచుకోండి",
        "comp_laptop_a": "🔵 ల్యాప్‌టాప్ ఎ (Laptop A)",
        "comp_laptop_b": "⚪ ల్యాప్‌టాప్ బి (Laptop B)",
        "comp_warning_diff": "⚠️ దయచేసి రెండు వేర్వేరు పరికరాలను ఎంచుకోండి.",
        "comp_error_unavail": "పరికర డేటా అందుబాటులో లేదు.",
        "comp_step2": "స్టెప్ 02 — పక్కపక్కనే",
        "comp_table_title": "📊 పోలిక పట్టిక",
        "comp_wins_label": "విజయాలు",
        "comp_categories": "📊 పోల్చిన విభాగాలు",
        "comp_step3": "స్టెప్ 03 — విజువల్",
        "comp_score_title": "📈 స్కోర్ పోలిక",
        "comp_radar_title": "సామర్థ్య రాడార్",
        "comp_breakdown_title": "స్కోర్ విభజన",
        "comp_step4": "స్టెప్ 04 — తీర్పు",
        "comp_best_choice": "🏆 ఉత్తమమైన ఎంపిక",
        "comp_winner_title": "🏆 విజేత · అత్యుత్తమ ఎంపిక",
        "comp_tie": "🤝 ఇది టై — రెండు పరికరాలు సమానంగా సరిపోలుతున్నాయి!",
        "comp_btn_home": "🏠 ప్రధాన పేజీకి తిరిగి వెళ్ళండి",
        "comp_footer": "కెరీర్ డివైస్ అడ్వైజర్ AI · పరికరాల పోలిక · హ్యాకథాన్ 2025",

        # About Page (about.py)
        "about_banner_title": "ℹ️ ఈ ప్రాజెక్ట్ గురించి",
        "about_banner_sub": "కెరీర్ ఆధారిత డివైస్ అడ్వైజర్ AI — ఆవిష్కరణల కోసం నిర్మించబడింది",
        "about_sec1_eyebrow": "విభాగం 01",
        "about_overview_title": "📋 ప్రాజెక్ట్ అవలోకనం",
        "about_overview_card1": "కెరీర్ ఆధారిత డివైస్ అడ్వైజర్ AI అనేది ఒక తెలివైన ల్యాప్‌టాప్ సిఫార్సుల వ్యవస్థ, ఇది మీ కెరీర్ ప్రొఫైల్‌ను విశ్లేషించడానికి మరియు మీ బడ్జెట్‌లో అత్యంత సరిఅయిన ల్యాప్‌టాప్‌లను సూచించడానికి Google Gemini AIని ఉపయోగిస్తుంది.",
        "about_overview_card2": "సాధారణ సిఫార్సుల ఇంజిన్‌ల వలె కాకుండా, మా సిస్టమ్ మీరు ఏమి చేస్తున్నారో అర్థం చేసుకుంటుంది — మీరు ML మోడల్‌లను రన్ చేసే డేటా సైంటిస్ట్ అయినా, 4K ఫుటేజీని రెండరింగ్ చేసే వీడియో ఎడిటర్ అయినా లేదా ఆన్‌లైన్ తరగతులకు హాజరయ్యే కాలేజీ విద్యార్థి అయినా — మరియు ఆ పని భారాన్ని నేరుగా హార్డ్‌వేర్ అవసరాలకు అనుసంధానిస్తుంది.",
        "about_overview_highlights": "ముఖ్య ముఖ్యాంశాలు",
        "about_overview_h1": "✅ AI-ఆధారిత కెరీర్-టు-హార్డ్‌వేర్ మ్యాపింగ్",
        "about_overview_h2": "✅ ₹ (రూపాయలు) లో నిజమైన భారతీయ మార్కెట్ ధరలు",
        "about_overview_h3": "✅ ఫ్యూチャー-ప్రూఫ్ స్కోరింగ్ అల్గారిథమ్",
        "about_overview_h4": "✅ పరికరాల పక్కపక్కనే పోలిక",
        "about_overview_h5": "✅ హ్యాకథాన్ 2025 కోసం నిర్మించబడింది",
        "about_sec2_eyebrow": "విభాగం 02",
        "about_problem_title": "🎯 సమస్య ప్రకటన",
        "about_problem_p1": "సరైన ల్యాప్‌టాప్‌ను ఎంచుకోవడం చాలా కష్టమైన విషయం. వందలాది మోడల్‌లు విస్తృత ధర పరిధిలో ఉండటంతో, చాలా మంది కొనుగోలుదారులు సాధారణ సమీక్షలపై ఆధారపడతారు, ఇవి వారి నిర్దిష్ట కెరీర్ అవసరాలను పరిగణనలోకి తీసుకోవు.",
        "about_problem_p2": "సైబర్ సెక్యూరిటీ ఇంజనీర్‌కు వీడియో ఎడిటర్ కంటే భిన్నమైన స్పెసిఫికేషన్లు అవసరం — అయినప్పటికీ చాలా సిఫార్సు సాధనాలు కొనుగోలుదారులందరినీ ఒకేలా పరిగణిస్తాయి. భారతీయ మార్కెట్లో బడ్జెట్ పరిమితులు (₹30K–₹2L) మరొక క్లిష్టతను జోడిస్తాయి.",
        "about_problem_p3": "మా పరిష్కారం కెరీర్ అవసరాలు మరియు హార్డ్‌వేర్ స్పెసిఫికేషన్‌ల మధ్య అంతరాన్ని తగ్గించడానికి జెమిని AIని ఉపయోగిస్తుంది, తక్షణమే వ్యక్తిగతీకరించిన, బడ్జెట్-అవగాహన సిఫార్సులను అందిస్తుంది.",
        "about_sec3_eyebrow": "విభాగం 03",
        "about_features_title": "✨ ముఖ్య లక్షణాలు",
        "about_sec4_eyebrow": "విభాగం 04",
        "about_tech_title": "🛠️ ఉపయోగించిన సాంకేతికతలు",
        "about_sec5_eyebrow": "విభాగం 05",
        "about_team_title": "👥 బృందం సమాచారం",
        "about_try_now": "🚀 అడ్వైజర్‌ను ఇప్పుడే ప్రయత్నిండి",
        "about_footer": "కెరీర్ డివైస్ అడ్వైజర్ AI · పరిచయం · హ్యాకథాన్ 2025 · గూగుల్ జెమిని ద్వారా శక్తిని పొందింది",
        
        # List items - Career Roles
        "role_Software Developer": "💻 సాఫ్ట్‌వేర్ డెవలపర్",
        "role_AI Engineer": "🤖 AI ఇంజనీర్",
        "role_Data Scientist": "📊 డేటా సైంటిస్ట్",
        "role_Cybersecurity Engineer": "🔐 సైబర్ సెక్యూరిటీ ఇంజనీర్",
        "role_Video Editor": "🎬 వీడియో ఎడిటర్",
        "role_College Student": "🎓 కాలేజీ విద్యార్థి",
        
        # List items - Tasks
        "task_Coding": "కోడింగ్",
        "task_AI/ML": "AI/ML",
        "task_Gaming": "గేమింగ్",
        "task_Video Editing": "వీడియో ఎడిటింగ్",
        "task_Android Development": "ఆండ్రాయిడ్ డెవలప్‌మెంట్",
        "task_Office Work": "ఆఫీస్ వర్క్",
        
        # List items - Durations
        "dur_1 Year": "1 సంవత్సరం",
        "dur_2 Years": "2 సంవత్సరాలు",
        "dur_3 Years": "3 సంవత్సరాలు",
        "dur_4 Years": "4 సంవత్సరాలు",
        "dur_5 Years": "5 సంవత్సరాలు",
        
        # Fields
        "CPU": "CPU",
        "RAM": "RAM",
        "Storage": "స్టోరేజ్ (Storage)",
        "GPU": "GPU",
        "Display": "డిస్ప్లే (Display)",
        "Battery": "బ్యాటరీ (Battery)",
        "Weight": "బరువు (Weight)",
        "OS": "OS",
        "Price": "ధర (Price)",
        "Match Score": "మ్యాచ్ స్కోర్ (Match Score)",
        "Future-Proof": "ఫ్యూచర్-ప్రూఫ్ (Future-Proof)",
        "dim_performance": "పనితీరు (Performance)",
        "dim_portability": "పోర్టబిలిటీ (Portability)",
        "dim_value": "విలువ (Value)",
        
        # About Features
        "about_f1_title": "Career-Aware AI",
        "about_f1_desc": "మీ కెరీర్ పాత్రను హార్డ్‌వేర్ అవసరాలకు అనుసంధానిస్తుంది",
        "about_f2_title": "భారతీయ బడ్జెట్ సరిపోలిక",
        "about_f2_desc": "మొత్తం ₹30,000–₹2,00,000 భారతీయ ల్యాప్‌టాప్ మార్కెట్‌ను కవర్ చేస్తుంది",
        "about_f3_title": "ఫ్యూచర్-ప్రూఫ్ స్కోరింగ్",
        "about_f3_desc": "మీ వినియోగ సమయం ఆధారంగా ల్యాప్‌టాప్ జీవితకాలాన్ని స్కోర్ చేస్తుంది",
        "about_f4_title": "స్పెసిఫికేషన్ సిఫార్సు",
        "about_f4_desc": "మీ ప్రొఫైల్ కోసం అనుకూలమైన CPU/RAM/GPU/స్టోరేజ్ స్పెసిఫికేషన్‌లను సృష్టిస్తుంది",
        "about_f5_title": "పరికరాల పోలిక",
        "about_f5_desc": "రాడార్ చార్ట్‌లు మరియు విజేత తీర్పుతో పక్కపక్కనే పోలిక పట్టిక",
        "about_f6_title": "జెమిని ఇంటిగ్రేషన్",
        "about_f6_desc": "తెలివైన AI విశ్లేషణ కోసం Google జెమిని API ద్వారా శక్తిని పొందింది",
        "about_f7_title": "విజువల్ అనలిటిక్స్",
        "about_f7_desc": "సామర్థ్య ప్రొఫైల్‌లు మరియు స్కోర్‌ల కోసం ఇంటరాక్టివ్ ప్లాట్లీ చార్ట్‌లు",
        "about_f8_title": "తక్షణ ఫలితాలు",
        "about_f8_desc": "ఆఫ్‌లైన్ డెమోల కోసం మాక్ ఫాల్‌బ్యాక్‌తో నిజ-సమయ విశ్లేషణ",
        
        # About Team
        "about_team1_role": "Streamlit UI డెవలపర్",
        "about_team1_desc": "ఫ్రంటెండ్, నావిగేషన్ మరియు CSS డిజైన్ సిస్టమ్‌ను నిర్మించారు",
        "about_team2_role": "AI ఇంజనీర్",
        "about_team2_desc": "జెమిని APIని అనుసంధానించారు మరియు analyze_requirements()ని నిర్మించారు",
        "about_team3_role": "సిఫార్సుల ఇంజిన్",
        "about_team3_desc": "recommend_devices() మరియు ల్యాప్‌టాప్ డేటాబేస్‌ను అభివృద్ధి చేశారు",
        "about_team4_role": "డేటా & టెస్టింగ్",
        "about_team4_desc": "డేటాసెట్‌లు, టెస్టింగ్ మరియు ఫ్యూచర్-ప్రూఫ్ స్కోరింగ్‌ను నిర్వహించారు",
        "tech_streamlit": "Streamlit",
        "tech_streamlit_desc": "వెబ్ యాప్ ఫ్రేమ్‌వర్క్",
        "tech_python": "Python 3.11",
        "tech_python_desc": "ప్రధాన ప్రోగ్రామింగ్ భాష",
        "tech_gemini": "Google Gemini",
        "tech_gemini_desc": "AI ఇంజిన్",
        "tech_pandas": "Pandas",
        "tech_pandas_desc": "డేటా హ్యాండ్లింగ్",
        "tech_plotly": "Plotly",
        "tech_plotly_desc": "డేటా విజువలైజేషన్స్",
        "tech_css": "Custom CSS",
        "tech_css_desc": "UI డిజైన్",
        "about_team1_name": "టీమ్ సభ్యుడు 1",
        "about_team2_name": "టీమ్ సభ్యుడు 2",
        "about_team3_name": "టీమ్ సభ్యుడు 3",
        "about_team4_name": "టీమ్ సభ్యుడు 4",
        "mock_cpu": "ఇంటెల్ కోర్ i5/i7 లేదా ఏఎండీ రైజెన్ 5/7 (Intel Core i5/i7 or AMD Ryzen 5/7)",
        "mock_ram": "16 GB DDR4/DDR5",
        "mock_storage": "512 GB NVMe SSD",
        "mock_gpu": "ప్రత్యేక GPU కి ప్రాధాన్యత (Dedicated GPU preferred)",
        "mock_display": "15.6 అంగుళాల FHD IPS 120Hz+",
        "mock_battery": "6+ గంటలు",
        "mock_weight": "2.5 కేజీల కంటే తక్కువ",
        "mock_os": "విండోస్ 11 హోమ్ (Windows 11 Home)",
        "mock_reasoning": "{role}గా మీ ప్రొఫైల్ మరియు {budget} బడ్జెట్ ఆధారంగా, ఈ స్పెసిఫికేషన్‌లు {duration} వరకు ఫ్యూచర్-ప్రూఫ్‌గా ఉంటూ {tasks}ని సమర్థవంతంగా నిర్వహిస్తాయి."
    }
}

REPLACEMENTS_HN = {
    "GB RAM": "जीबी रैम",
    "GB SSD": "जीबी एसएसडी",
    "Unified": "यूनिफाइड",
    "hrs": "घंटे",
    "hr": "घंटा",
    "hours": "घंटे",
    "kg": "किग्रा",
    "Not specified": "निर्दिष्ट नहीं",
    "Integrated": "एकीकृत",
    "Graphics": "ग्राफिक्स",
    "Dedicated": "समर्पित",
    "preferred": "पसंदीदा",
    "Under": "से कम",
    "minimum": "न्यूनतम",
    "Check exact display and weight before buying": "खरीदने से पहले सटीक डिस्प्ले और वजन की जांच करें",
    "Efficient graphics": "कुशल ग्राफिक्स",
    "Dedicated GPU": "समर्पित जीपीयू",
    "Budget": "बजट",
    "Value": "मूल्य",
    "Mid-Range": "मध्यम श्रेणी",
    "Premium": "प्रीमियम",
    "Gaming": "गेमिंग",
    "High-End Gaming": "हाई-एंड गेमिंग",
    "Ultra Premium": "अल्ट्रा प्रीमियम",
    "Recommended": "अनुशंसित",
    "Affordable": "किफायती",
    "Good battery": "अच्छी बैटरी",
    "Light": "हल्का",
    "Integrated GPU": "एकीकृत जीपीयू",
    "Basic build": "बुनियादी निर्माण",
    "OLED display": "ओएलईडी डिस्प्ले",
    "Good value": "अच्छा मूल्य",
    "Decent CPU": "सभ्य सीपीयू",
    "Plastic body": "प्लास्टिक बॉडी",
    "No dGPU": "कोई समर्पित जीपीयू नहीं",
    "16 GB RAM": "16 जीबी रैम",
    "Average battery": "औसत बैटरी",
    "Slightly heavy": "थोड़ा भारी",
    "1 TB storage": "1 टीबी स्टोरेज",
    "Long battery": "लंबी बैटरी",
    "Basic design": "बुनियादी डिजाइन",
    "Short battery": "कम बैटरी",
    "Heavier": "अधिक भारी",
    "Runs warm": "गर्म होता है",
    "Best battery": "सर्वोत्तम बैटरी",
    "Silent design": "मौन डिजाइन",
    "Premium build": "प्रीमियम निर्माण",
    "macOS only": "केवल macOS",
    "256 GB base": "256 जीबी बेस",
    "Costly": "महंगा",
    "Balanced GPU": "संतुलित जीपीयू",
    "Moderate GPU": "मध्यम जीपीयू",
    "QHD display": "QHD डिस्प्ले",
    "Poor battery": "खराब बैटरी",
    "Very heavy": "बहुत भारी",
    "Runs hot": "बहुत गर्म होता है",
    "XDR display": "XDR डिस्प्ले",
    "M3 chip": "M3 चिप",
    "Very expensive": "बहुत महंगा",
    "Limited RAM": "सीमित रैम",
    "Windows 11": "विंडोज 11",
    "Windows/macOS/Linux": "विंडोज/मैकओएस/लिनक्स"
}

REPLACEMENTS_TE = {
    "GB RAM": "GB ర్యామ్",
    "GB SSD": "GB SSD",
    "Unified": "యూనిఫైడ్",
    "hrs": "గంటలు",
    "hr": "గంట",
    "hours": "గంటలు",
    "kg": "కేజీలు",
    "Not specified": "పేర్కొనబడలేదు",
    "Integrated": "సమీకృత",
    "Graphics": "గ్రాఫిక్స్",
    "Dedicated": "ప్రత్యేక",
    "preferred": "ప్రాధాన్యత",
    "Under": "కంటే తక్కువ",
    "minimum": "కనీసం",
    "Check exact display and weight before buying": "కొనుగోలు చేయడానికి ముందు ఖచ్చితమైన ప్రదర్శన మరియు బరువును తనిఖీ చేయండి",
    "Efficient graphics": "సమర్థవంతమైన గ్రాఫిక్స్",
    "Dedicated GPU": "ప్రత్యేక GPU",
    "Budget": "బడ్జెట్",
    "Value": "విలువ",
    "Mid-Range": "మిడ్-రేంజ్",
    "Premium": "ప్రీమియం",
    "Gaming": "గేమింగ్",
    "High-End Gaming": "హై-ఎండ్ గేమింగ్",
    "Ultra Premium": "అల్ట్రా ప్రీమియం",
    "Recommended": "సిఫార్సు చేయబడింది",
    "Affordable": "అందుబాటు ధర",
    "Good battery": "మంచి బ్యాటరీ",
    "Light": "తేలికైనది",
    "Integrated GPU": "సమీకృత GPU",
    "Basic build": "ప్రాథమిక బిల్డ్",
    "OLED display": "OLED డిస్ప్లే",
    "Good value": "మంచి విలువ",
    "Decent CPU": "మంచి CPU",
    "Plastic body": "ప్లాస్టిక్ బాడీ",
    "No dGPU": "ప్రత్యేక GPU లేదు",
    "16 GB RAM": "16 GB ర్యామ్",
    "Average battery": "సగటు బ్యాటరీ",
    "Slightly heavy": "కొద్దిగా బరువు",
    "1 TB storage": "1 TB స్టోరేజ్",
    "Long battery": "ఎక్కువ బ్యాటరీ",
    "Basic design": "సాధారణ డిజైన్",
    "Short battery": "తక్కువ బ్యాటరీ",
    "Heavier": "ఎక్కువ బరువు",
    "Runs warm": "వేడెక్కుతుంది",
    "Best battery": "అత్యుత్తమ బ్యాటరీ",
    "Silent design": "నిశ్శబ్ద డిజైన్",
    "Premium build": "ప్రీమియం బిల్డ్",
    "macOS only": "macOS మాత్రమే",
    "256 GB base": "256 GB బేస్",
    "Costly": "ఖరీదైనది",
    "Balanced GPU": "సమతుల్య GPU",
    "Moderate GPU": "మధ్యస్థ GPU",
    "QHD display": "QHD డిస్ప్లే",
    "Poor battery": "తక్కువ బ్యాటరీ లైఫ్",
    "Very heavy": "చాలా బరువు",
    "Runs hot": "బాగా వేడెక్కుతుంది",
    "XDR display": "XDR డిస్ప్లే",
    "M3 chip": "M3 చిప్",
    "Very expensive": "చాలా ఖరీదైనది",
    "Limited RAM": "పరిమిత ర్యామ్",
    "Windows 11": "విండోస్ 11",
    "Windows/macOS/Linux": "విండోస్/macOS/లైనక్స్"
}

# Translate function
def t(key, default=None):
    if key is None:
        return default
        
    # Retrieve language from session state
    lang = st.session_state.get("language", "English")
    # Clean up to simple language keys
    if "Hindi" in lang:
        lang_key = "Hindi"
    elif "Telugu" in lang:
        lang_key = "Telugu"
    else:
        lang_key = "English"

    lang_dict = TRANSLATIONS.get(lang_key, TRANSLATIONS["English"])
    translated = lang_dict.get(key)
    
    # If there is a direct translation key, use it
    if translated is not None:
        return translated

    # Otherwise, fall back to default or key
    val = default if default is not None else key
    if not isinstance(val, str):
        return val

    # Apply replacement dictionary for dynamic string parts if not English
    if lang_key == "Hindi":
        for k, v in REPLACEMENTS_HN.items():
            val = val.replace(k, v)
    elif lang_key == "Telugu":
        for k, v in REPLACEMENTS_TE.items():
            val = val.replace(k, v)

    return val

def get_theme_css():
    theme = st.session_state.get("theme_mode", "Light")
    base_css = """
<style>
/* Floating theme toggle */
.st-key-theme_toggle {
    position: fixed !important;
    top: 16px !important;
    right: 24px !important;
    z-index: 99991 !important;
    width: auto !important;
    background: transparent !important;
}

/* Centralized font family overrides */
html, body, [data-testid="stAppViewContainer"], .stApp {
    font-family: 'Inter', -apple-system, sans-serif !important;
}

/* Unified sidebar styling */
[data-testid="stSidebar"] {
    border-right: none !important;
}

/* Sidebar navigation links structural */
a[data-testid="stSidebarNavLink"] {
    transition: all 0.2s !important;
    border-radius: 8px !important;
    text-decoration: none !important;
}
a[data-testid="stSidebarNavLink"] p,
a[data-testid="stSidebarNavLink"] span {
    font-size: 0.95rem !important;
    font-weight: 600 !important;
}
a[data-testid="stSidebarNavLink"][aria-current="page"] p,
a[data-testid="stSidebarNavLink"][aria-current="page"] span {
    font-weight: 800 !important;
}

/* Unified buttons structural */
.stButton button,
div[data-testid="stButton"] button {
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2rem !important;
    font-size: 0.92rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.03em !important;
    transition: all 0.25s ease !important;
    min-height: 44px !important;
}
.stButton button p, .stButton button span,
.stButton button div, .stButton button * {
    font-weight: 700 !important;
}
.stButton button:hover {
    transform: translateY(-2px) !important;
}
.stButton button:active {
    transform: translateY(0) !important;
}

/* Custom Card Class definitions */
.summary-card {
    border-radius: 10px;
    padding: 1.1rem 1.3rem;
    font-size: 0.86rem;
    line-height: 1.6;
    margin-top: 0.5rem;
}
.summary-row {
    margin-bottom: 0.45rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.summary-row:last-child {
    margin-bottom: 0;
}
.summary-row strong {
    font-weight: 700 !important;
}

.powered-by-card {
    border-radius: 10px;
    padding: 0.9rem 1.1rem;
    margin-top: 1rem;
    line-height: 1.5;
}
.pb-card-title {
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.35rem;
}
.pb-card-engine {
    font-size: 0.82rem !important;
    font-weight: 600 !important;
}
.pb-card-tech {
    font-size: 0.7rem !important;
    margin-top: 3px;
}

.future-score-box {
    border-radius: 12px;
    padding: 1.1rem 1.3rem;
    line-height: 1.4;
}
.fs-box-title {
    font-size: 0.7rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.7rem;
}
.fs-box-value {
    font-size: 2.5rem !important;
    font-weight: 900 !important;
    letter-spacing: -0.03em;
    line-height: 1;
}
.fs-box-max {
    font-size: 1rem !important;
    font-weight: 600 !important;
    margin-left: 2px;
}

.why-laptop-box {
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.wl-box-title {
    font-size: 0.7rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.8rem;
}

.tie-box {
    border-radius: 14px;
    padding: 2rem;
    text-align: center;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
}

/* Prevent multiselect tag text clipping globally */
.stMultiSelect [data-baseweb="tag"] {
    padding-left: 8px !important;
    margin-left: 4px !important;
}
.stMultiSelect [data-baseweb="tag"] span {
    margin-left: 2px !important;
}
</style>
"""
    if theme == "Light":
        light_css = """
<style>
/* ── Light Mode Styles ── */
[data-testid="stSidebar"] {
    background: #F8FAFC !important;
    box-shadow: 2px 0 10px rgba(15, 23, 42, 0.05) !important;
    border-right: 1px solid #E2E8F0 !important;
}
.stApp {
    background: #FFFFFF !important;
    color: #1E293B !important;
}

/* Sidebar Text & Nav */
[data-testid="stSidebar"] * {
    color: #1E293B !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] * {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] input {
    color: #1E293B !important;
    -webkit-text-fill-color: #1E293B !important;
}
[data-testid="stSidebar"] strong {
    color: #0F172A !important;
}
a[data-testid="stSidebarNavLink"] p,
a[data-testid="stSidebarNavLink"] span {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
}
a[data-testid="stSidebarNavLink"]:hover {
    background: rgba(79, 70, 229, 0.06) !important;
}
a[data-testid="stSidebarNavLink"]:hover p,
a[data-testid="stSidebarNavLink"]:hover span {
    color: #4F46E5 !important;
    -webkit-text-fill-color: #4F46E5 !important;
}
a[data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(79, 70, 229, 0.1) !important;
}
a[data-testid="stSidebarNavLink"][aria-current="page"] p,
a[data-testid="stSidebarNavLink"][aria-current="page"] span {
    color: #4F46E5 !important;
    -webkit-text-fill-color: #4F46E5 !important;
}

/* Sidebar Custom elements */
.sb-step {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
}
.sb-step span {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
}
.sb-step-num {
    background: #E2E8F0 !important;
    border: 1px solid #CBD5E1 !important;
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
}

/* Scrollbar */
::-webkit-scrollbar-track { background: #FFFFFF !important; }
::-webkit-scrollbar-thumb { background: #E2E8F0 !important; }
::-webkit-scrollbar-thumb:hover { background: #CBD5E1 !important; }

/* Text colors */
.stApp p, .stApp li, .stApp span {
    color: #475569 !important;
}
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, .stApp strong {
    color: #0F172A !important;
}
label {
    color: #0F172A !important;
}

/* Button colors */
.stButton button,
div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #4F46E5, #6366F1) !important;
    color: #ffffff !important;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.2) !important;
}
.stButton button p, .stButton button span,
.stButton button div, .stButton button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
.stButton button:hover {
    background: linear-gradient(135deg, #4338CA, #4F46E5) !important;
    box-shadow: 0 6px 20px rgba(79, 70, 229, 0.3) !important;
}

/* Unified banners */
.page-banner, .hero-section {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%) !important;
    border: 1px solid #1E293B !important;
}
/* Force banner text white — banner always has dark bg in both modes */
.page-banner .pb-label,
.page-banner .pb-sub,
.hero-section .hero-badge {
    color: rgba(255, 255, 255, 0.75) !important;
    -webkit-text-fill-color: rgba(255, 255, 255, 0.75) !important;
}
.page-banner .pb-title,
.hero-section .hero-title {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
.page-banner .pb-chip-k {
    color: rgba(255, 255, 255, 0.65) !important;
    -webkit-text-fill-color: rgba(255, 255, 255, 0.65) !important;
}
.page-banner .pb-chip-v {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Cards & Widgets */
.feature-card, [data-testid="stMetric"], .spec-card, .reasoning-box, .info-card, .tech-pill, .budget-display, .laptop-card, .dev-hdr-b, .problem-card {
    background: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.02) !important;
}
.fc-title, [data-testid="stMetricValue"], .spec-val, .tech-pill:hover, .budget-value, .lc-name, .lc-price, .pro-item, .dh-name-b, .dh-price-b, .fr-title {
    color: #0F172A !important;
}
.fc-desc, [data-testid="stMetricLabel"], .spec-key, .budget-label, .lc-brand, .pro-head, .dh-brand-b, .fr-desc {
    color: #64748B !important;
}

/* Custom cards */
.summary-card {
    background: #F8FAFC !important;
    border: 1px solid #E2E8F0 !important;
}
.summary-row strong {
    color: #0F172A !important;
}
.summary-row span {
    color: #475569 !important;
}
.summary-budget-val {
    color: #4F46E5 !important;
}

.powered-by-card {
    background: rgba(79, 70, 229, 0.06) !important;
    border: 1px solid rgba(79, 70, 229, 0.12) !important;
}
.pb-card-title {
    color: #4F46E5 !important;
}
.pb-card-engine {
    color: #0F172A !important;
}
.pb-card-tech {
    color: #64748B !important;
}

.future-score-box {
    background: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.02) !important;
}
.fs-box-title {
    color: #4F46E5 !important;
}
.fs-box-value {
    color: #1E293B !important;
}
.fs-box-max {
    color: #64748B !important;
}

.why-laptop-box {
    background: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.02) !important;
}
.wl-box-title {
    color: #4F46E5 !important;
}

.tie-box {
    background: rgba(79, 70, 229, 0.04) !important;
    border: 1px solid rgba(79, 70, 229, 0.12) !important;
    color: #4F46E5 !important;
}

/* Comparison cells */
.cmp-neutral {
    background: #F1F5F9 !important;
    color: #334155 !important;
    border: 1px solid #E2E8F0 !important;
}
.cmp-lose {
    background: #F8FAFC !important;
    color: #64748B !important;
}
.cmp-win-a {
    background: #4F46E5 !important;
    color: #ffffff !important;
}
.cmp-win-b {
    background: #6366F1 !important;
    color: #ffffff !important;
}

/* About section feature rows */
.feature-row {
    border-bottom-color: #E2E8F0 !important;
}
.feature-row:hover {
    background: #F8FAFC !important;
}

/* About Page Custom Classes in Light Mode */
.about-p-main {
    font-size: 0.92rem !important;
    line-height: 1.8 !important;
    color: #475569 !important;
}
.about-p-sub {
    font-size: 0.87rem !important;
    line-height: 1.75 !important;
    color: #64748B !important;
    margin-top: 0.8rem !important;
}
.highlights-box {
    background: #F8FAFC !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 10px !important;
    padding: 0.9rem 1rem !important;
    margin-top: 1rem !important;
}
.highlights-title {
    font-size: 0.7rem !important;
    font-weight: 700 !important;
    color: #2563EB !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    margin-bottom: 0.5rem !important;
}
.highlights-content {
    font-size: 0.82rem !important;
    color: #475569 !important;
    line-height: 1.7 !important;
}
.tech-card {
    background: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 14px !important;
    padding: 1.5rem !important;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04) !important;
}
.tech-pill-name {
    font-size: 0.84rem !important;
    font-weight: 700 !important;
    color: #4F46E5 !important;
}
.tech-pill-desc {
    font-size: 0.68rem !important;
    color: #64748B !important;
}

/* Widget Form Select Elements in Light Mode */
div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-color: #E2E8F0 !important;
    color: #0F172A !important;
}
.stMultiSelect [data-baseweb="tag"] {
    background: #F1F5F9 !important;
    border: 1px solid #E2E8F0 !important;
}
.stMultiSelect [data-baseweb="tag"] span {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
}
</style>
"""
        return base_css + light_css
    if theme == "Dark":
        dark_css = """
<style>
/* ── Dark Mode Styles ── */
[data-testid="stSidebar"] {
    background: #04060A !important;
    box-shadow: 4px 0 24px rgba(0, 0, 0, 0.3) !important;
    border-right: 1px solid #151E2E !important;
}
.stApp {
    background: #090D16 !important;
    color: #CBD5E1 !important;
}

/* Sidebar Text & Nav */
[data-testid="stSidebar"] * {
    color: #CBD5E1 !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] * {
    color: #CBD5E1 !important;
    -webkit-text-fill-color: #CBD5E1 !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] input {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
[data-testid="stSidebar"] strong {
    color: #FFFFFF !important;
}
a[data-testid="stSidebarNavLink"] p,
a[data-testid="stSidebarNavLink"] span {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
}
a[data-testid="stSidebarNavLink"]:hover {
    background: rgba(255, 255, 255, 0.08) !important;
}
a[data-testid="stSidebarNavLink"]:hover p,
a[data-testid="stSidebarNavLink"]:hover span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
a[data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(255, 255, 255, 0.16) !important;
}
a[data-testid="stSidebarNavLink"][aria-current="page"] p,
a[data-testid="stSidebarNavLink"][aria-current="page"] span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Sidebar Custom elements */
.sb-step {
    color: #94A3B8 !important;
    -webkit-text-fill-color: #94A3B8 !important;
}
.sb-step span {
    color: #E2E8F0 !important;
    -webkit-text-fill-color: #E2E8F0 !important;
}
.sb-step-num {
    background: rgba(255, 255, 255, 0.1) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Scrollbar */
::-webkit-scrollbar-track { background: #090D16 !important; }
::-webkit-scrollbar-thumb { background: #1E293B !important; }
::-webkit-scrollbar-thumb:hover { background: #2D3748 !important; }

/* Text colors */
.stApp p, .stApp li, .stApp span {
    color: #94A3B8 !important;
}
.stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, .stApp strong {
    color: #F8FAFC !important;
}
label {
    color: #F8FAFC !important;
}

/* Button colors */
.stButton button,
div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #6366F1, #818CF8) !important;
    color: #ffffff !important;
    box-shadow: 0 4px 14px rgba(99, 102, 241, 0.3) !important;
}
.stButton button p, .stButton button span,
.stButton button div, .stButton button * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
.stButton button:hover {
    background: linear-gradient(135deg, #4F46E5, #6366F1) !important;
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4) !important;
}

/* Unified Banners */
.page-banner, .hero-section {
    background: linear-gradient(135deg, #04060A 0%, #0F172A 100%) !important;
    border: 1px solid #1E293B !important;
}

/* Cards & Widgets */
.feature-card, [data-testid="stMetric"], .spec-card, .reasoning-box, .info-card, .tech-pill, .budget-display, .laptop-card, .dev-hdr-b, .problem-card {
    background: #151E2E !important;
    border: 1px solid #1E293B !important;
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.2) !important;
}
.fc-title, [data-testid="stMetricValue"], .spec-val, .tech-pill:hover, .budget-value, .lc-name, .lc-price, .pro-item, .dh-name-b, .dh-price-b, .fr-title {
    color: #FFFFFF !important;
}
.fc-desc, [data-testid="stMetricLabel"], .spec-key, .budget-label, .lc-brand, .pro-head, .dh-brand-b, .fr-desc {
    color: #94A3B8 !important;
}

/* Custom cards */
.summary-card {
    background: #151E2E !important;
    border: 1px solid #1E293B !important;
}
.summary-row strong {
    color: #F8FAFC !important;
}
.summary-row span {
    color: #94A3B8 !important;
}
.summary-budget-val {
    color: #818CF8 !important;
}

.powered-by-card {
    background: rgba(99, 102, 241, 0.1) !important;
    border: 1px solid rgba(99, 102, 241, 0.2) !important;
}
.pb-card-title {
    color: #BAE6FD !important;
}
.pb-card-engine {
    color: #ffffff !important;
}
.pb-card-tech {
    color: #94A3B8 !important;
}

.future-score-box {
    background: #151E2E !important;
    border: 1px solid #1E293B !important;
}
.fs-box-title {
    color: #BAE6FD !important;
}
.fs-box-value {
    color: #ffffff !important;
}
.fs-box-max {
    color: #94A3B8 !important;
}

.why-laptop-box {
    background: #151E2E !important;
    border: 1px solid #1E293B !important;
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.2) !important;
}
.wl-box-title {
    color: #BAE6FD !important;
}

.tie-box {
    background: rgba(99, 102, 241, 0.08) !important;
    border: 1px solid rgba(99, 102, 241, 0.18) !important;
    color: #ffffff !important;
}

/* Comparison cells */
.cmp-neutral {
    background: #151E2E !important;
    color: #CBD5E1 !important;
    border-color: #1E293B !important;
}
.cmp-lose {
    background: #090D16 !important;
    color: #64748B !important;
}
.cmp-win-a {
    background: #6366F1 !important;
    color: #ffffff !important;
}
.cmp-win-b {
    background: #818CF8 !important;
    color: #ffffff !important;
}

/* About section feature rows */
.feature-row {
    border-bottom-color: #1E293B !important;
}
.feature-row:hover {
    background: #1E293B !important;
}

/* About Page Custom Classes in Dark Mode */
.about-p-main {
    font-size: 0.92rem !important;
    line-height: 1.8 !important;
    color: #CBD5E1 !important;
}
.about-p-sub {
    font-size: 0.87rem !important;
    line-height: 1.75 !important;
    color: #94A3B8 !important;
    margin-top: 0.8rem !important;
}
.highlights-box {
    background: #0F172A !important;
    border: 1px solid #1E293B !important;
    border-radius: 10px !important;
    padding: 0.9rem 1rem !important;
    margin-top: 1rem !important;
}
.highlights-title {
    font-size: 0.7rem !important;
    font-weight: 700 !important;
    color: #BAE6FD !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    margin-bottom: 0.5rem !important;
}
.highlights-content {
    font-size: 0.82rem !important;
    color: #94A3B8 !important;
    line-height: 1.7 !important;
}
.tech-card {
    background: #151E2E !important;
    border: 1px solid #1E293B !important;
    border-radius: 14px !important;
    padding: 1.5rem !important;
    box-shadow: 0 4px 24px rgba(0, 0, 0, 0.2) !important;
}
.tech-pill-name {
    font-size: 0.84rem !important;
    font-weight: 700 !important;
    color: #818CF8 !important;
}
.tech-pill-desc {
    font-size: 0.68rem !important;
    color: #94A3B8 !important;
}

/* Widget Form Select Elements in Dark Mode */
div[data-baseweb="select"] > div {
    background: #151E2E !important;
    border-color: #1E293B !important;
    color: #CBD5E1 !important;
}
.stMultiSelect [data-baseweb="tag"] {
    background: #1E293B !important;
    border: 1px solid #334155 !important;
}
.stMultiSelect [data-baseweb="tag"] span {
    color: #CBD5E1 !important;
    -webkit-text-fill-color: #CBD5E1 !important;
}
</style>
"""
        return base_css + dark_css

def translate_text(text, target_language=None):
    if not text:
        return text
        
    if target_language is None:
        target_language = st.session_state.get("language", "English")
        
    # Clean up to simple language keys
    if "Hindi" in target_language:
        lang_key = "Hindi"
    elif "Telugu" in target_language:
        lang_key = "Telugu"
    else:
        lang_key = "English"
        
    if lang_key == "English":
        return text
        
    # Cache lookup
    if "translation_cache" not in st.session_state:
        st.session_state["translation_cache"] = {}
        
    cache_key = (text, lang_key)
    if cache_key in st.session_state["translation_cache"]:
        return st.session_state["translation_cache"][cache_key]
        
    # Dynamic translation using Gemini
    try:
        import os
        from google import genai
        active_api_key = st.session_state.get("gemini_api_key", "") or os.getenv("GEMINI_API_KEY")
        if not active_api_key:
            return text
            
        client = genai.Client(api_key=active_api_key)
        prompt = (
            f"Translate the following text to {lang_key}. "
            f"Translate it naturally, preserve any emoji or technical terms, and keep markdown formatting exact. "
            f"Do not include any notes, thoughts, taglines, explanations or notes. Output only the translated text.\n\n"
            f"{text}"
        )
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        translated = response.text.strip()
        if translated:
            st.session_state["translation_cache"][cache_key] = translated
            return translated
    except Exception as e:
        st.sidebar.error(f"Translation Error: {str(e)}")
        
    return text
