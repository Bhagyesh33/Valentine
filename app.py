import streamlit as st
import random
from datetime import datetime
import time
import base64
from PIL import Image
import io

# Page config - must be the first Streamlit command
st.set_page_config(
    page_title="A Special Message for You 💝",
    page_icon="💌",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Hide sidebar and add custom styling
st.markdown("""
    <style>
    /* Hide sidebar */
    .css-1d391kg {display: none}
    
    /* Override Streamlit's default text colors */
    .stApp {
        background: linear-gradient(135deg, #ff0844 0%, #ffb199 100%);
    }
    
    /* Ensure all text is visible */
    p, h1, h2, h3, h4, h5, h6, li, span, div {
        color: #333333 !important;
    }
    
    /* Special white text for dark backgrounds */
    .white-text {
        color: #ffffff !important;
    }
    
    /* Heart animation */
    @keyframes heartbeat {
        0% { transform: scale(1); }
        50% { transform: scale(1.2); }
        100% { transform: scale(1); }
    }
    
    .heart {
        color: #ff1744 !important;
        font-size: 50px;
        animation: heartbeat 1.5s infinite;
        text-align: center;
    }
    
    /* Secret message styling */
    .secret-message {
        background: rgba(255, 255, 255, 0.95);
        padding: 30px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        text-align: center;
        font-size: 24px;
        color: #333333 !important;
        margin: 20px 0;
        border: 3px solid #ff6b6b;
    }
    
    /* Glowing text - ensure visibility */
    .glow {
        font-size: 48px;
        color: #ffffff !important;
        text-align: center;
        text-shadow: 0 0 10px #fff, 0 0 20px #ff4da6, 0 0 30px #ff4da6;
    }
    
    /* Surprise box */
    .surprise-box {
        background: linear-gradient(45deg, #FE6B8B 30%, #FF8E53 90%);
        padding: 40px;
        border-radius: 30px;
        color: #ffffff !important;
        text-align: center;
        cursor: pointer;
        transition: transform 0.3s;
        margin: 20px 0;
    }
    
    .surprise-box h1, .surprise-box h3, .surprise-box p, .surprise-box li {
        color: #ffffff !important;
    }
    
    .surprise-box ul {
        color: #ffffff !important;
        text-align: left;
    }
    
    /* Love letter style */
    .love-letter {
        font-family: 'Dancing Script', cursive;
        background: #fff9f0;
        padding: 40px;
        border-radius: 10px;
        box-shadow: 0 0 20px rgba(0,0,0,0.1);
        border: 2px solid #ffb6c1;
        font-size: 20px;
        line-height: 1.8;
        color: #333333 !important;
    }
    
    .love-letter h2, .love-letter h3, .love-letter p {
        color: #333333 !important;
    }
    
    /* Countdown timer */
    .countdown {
        font-size: 36px;
        font-weight: bold;
        color: #ffffff !important;
        text-align: center;
        background: rgba(0,0,0,0.2);
        padding: 20px;
        border-radius: 50px;
    }
    
    /* Dream boxes - NEW */
    .dream-box {
        background: rgba(255, 255, 255, 0.9);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 10px 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        border: 2px solid #ffb6c1;
    }
    
    .dream-box h3 {
        color: #ff4d6d !important;
        margin-bottom: 10px;
    }
    
    .dream-box p {
        color: #333333 !important;
        font-size: 16px;
    }
    
    /* Wish cards - NEW */
    .wish-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        margin: 10px 0;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }
    
    .wish-card h3, .wish-card p {
        color: #ffffff !important;
    }
    
    /* Add Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&display=swap');
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'unlocked' not in st.session_state:
    st.session_state.unlocked = False
if 'surprise_shown' not in st.session_state:
    st.session_state.surprise_shown = False
if 'current_step' not in st.session_state:
    st.session_state.current_step = 1
if 'wishes' not in st.session_state:
    st.session_state.wishes = []

# Create a secret password (customize this!)
SECRET_PASSWORD = "098983"  # Change this to something special between you two
GIRLFRIEND_NAME = "Nidhi"  # Change this to her name
YOUR_NAME = "Bhagyesh"  # Change this to your name

# Main app
if not st.session_state.unlocked:
    # Locked screen
    col1, col2, col3 = st.columns([1,2,1])
    
    with col2:
        # Animated heart
        st.markdown('<p class="heart">❤️</p>', unsafe_allow_html=True)
        
        st.markdown("""
            <h1 style='text-align: center; color: white; font-size: 36px;'>
                A Secret Message Awaits...
            </h1>
            <p style='text-align: center; color: white; font-size: 18px;'>
                Only for someone special 💕
            </p>
        """, unsafe_allow_html=True)
        
        # Password input
        password = st.text_input("", type="password", placeholder="Enter the secret password...")
        
        if st.button("🔓 Unlock", use_container_width=True):
            if password.lower() == SECRET_PASSWORD:
                st.session_state.unlocked = True
                st.balloons()
                st.rerun()
            else:
                st.error("❌ Hmm... that's not the right password. Try again!")
                
        # Hint
        st.markdown("""
            <p style='text-align: center; color: rgba(255,255,255,0.7); font-size: 14px; margin-top: 50px;'>
                💝 Hint: It's what I feel for you...
            </p>
        """, unsafe_allow_html=True)

else:
    # Unlocked content - The Surprise!
    
    # Personal greeting
    st.markdown(f"""
        <h1 class='glow'>
            ✨ Surprise {GIRLFRIEND_NAME}! ✨
        </h1>
    """, unsafe_allow_html=True)
    
    # Create new tabs focused on future and feelings
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "💌 Love Letter", 
        "🌟 Our Future Dreams", 
        "🎁 Special Gift",
        "❓ Why I Like You",
        "💕 First Date Ideas"
    ])
    
# Tab 1: Personal Love Letter
    with tab1:
        st.markdown('<div class="love-letter">', unsafe_allow_html=True)
        
        st.markdown(f"""
        <h2 style='text-align: center; color: #ff4d6d;'>To My Dearest {GIRLFRIEND_NAME},</h2>
        
        <p style='text-indent: 30px;'>
        From the moment you came into my life, everything changed. You brought color to my world,
        laughter to my days, and love to my heart. Every moment with you feels like a beautiful dream,
        and I thank my lucky stars every day that I get to call you mine.
        </p>
        
        <p>
        Your smile brightens my darkest days, your laugh is my favorite melody, and your love
        is the greatest gift I've ever received. You're not just my girlfriend; you're my best friend,
        my confidante, and my partner in crime.
        </p>
        
        <p>
        On this Valentine's Day, I wanted to create something special, just for you. This app
        is made with love, code, and lots of thoughts of you. Every line of code was written
        thinking about how lucky I am to have you in my life.
        </p>
        
        <h3 style='text-align: center;'>I Love You More Than:</h3>
        """, unsafe_allow_html=True)
        
        # Fun comparison
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info("🍕 Pizza")
            st.caption("(And that's saying something!)")
        with col2:
            st.info("☕ Coffee")
            st.caption("(Even morning coffee!)")
        with col3:
            st.info("😴 Sleep")
            st.caption("(Yes, even sleep!)")
        
        st.markdown(f"""
        <p style='text-align: right; margin-top: 50px;'>
        Forever yours,<br>
        <strong>{YOUR_NAME}</strong> ❤️
        </p>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Kiss counter
        if st.button("💋 Send a Virtual Kiss"):
            for i in range(10):
                st.markdown(f"💋")
                time.sleep(0.1)
            st.success("Kiss delivered successfully! 💕")
    
    # Tab 2: Our Future Dreams (NEW - replaces memories)
    with tab2:
        st.markdown("""
            <h2 style='text-align: center; color: white;'>🌟 Our Beautiful Future Together</h2>
            <p style='text-align: center; color: white; font-size: 18px;'>
                Let's dream about all the wonderful things we could do together!
            </p>
        """, unsafe_allow_html=True)
        
        # Dream categories
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
                <div class='dream-box'>
                    <h3>☕ First Date Dreams</h3>
                    <p>✓ Coffee at a cozy café</p>
                    <p>✓ Walking in the park</p>
                    <p>✓ Watching the sunset</p>
                    <p>✓ Ice cream together</p>
                    <p>✓ Stargazing at night</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                <div class='dream-box'>
                    <h3>🎉 Fun Activities</h3>
                    <p>✓ Bowling night</p>
                    <p>✓ Movie marathon</p>
                    <p>✓ Cooking together</p>
                    <p>✓ Game night</p>
                    <p>✓ Beach day</p>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div class='dream-box'>
                    <h3>🌍 Places to Visit</h3>
                    <p>✓ Local carnival</p>
                    <p>✓ Theme park</p>
                    <p>✓ Botanical garden</p>
                    <p>✓ Art museum</p>
                    <p>✓ Concert together</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
                <div class='dream-box'>
                    <h3>💕 Romantic Moments</h3>
                    <p>✓ Picnic in the park</p>
                    <p>✓ Dancing together</p>
                    <p>✓ Sunrise breakfast</p>
                    <p>✓ Candlelight dinner</p>
                    <p>✓ Holding hands</p>
                </div>
            """, unsafe_allow_html=True)
        
        # Interactive dream builder
        st.markdown("---")
        st.markdown("<h3 style='color: white; text-align: center;'>✨ Add Your Own Dream</h3>", unsafe_allow_html=True)
        
        new_dream = st.text_input("What would you like to do together?")
        if st.button("Add to Our Dreams 💫"):
            if new_dream:
                st.session_state.wishes.append(new_dream)
                st.success(f"✨ '{new_dream}' added to our dream list!")
                st.balloons()
        
        # Display added dreams
        if st.session_state.wishes:
            st.markdown("<h3 style='color: white;'>💭 Our Dream List:</h3>", unsafe_allow_html=True)
            for i, wish in enumerate(st.session_state.wishes, 1):
                st.markdown(f"""
                    <div style='background: rgba(255,255,255,0.9); padding: 10px; 
                              border-radius: 10px; margin: 5px 0; text-align: center;'>
                        {i}. ✨ {wish}
                    </div>
                """, unsafe_allow_html=True)
    
    # Tab 3: Special Gift (Updated with wishes)
    with tab3:
        st.markdown("""
            <h2 style='text-align: center; color: white;'>🎀 A Special Gift Just For You</h2>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1,2,1])
        
        with col2:
            # Gift box that opens
            if st.button("🎁 Click to Open Your Gift", use_container_width=True):
                st.session_state.surprise_shown = True
            
            if st.session_state.surprise_shown:
                st.balloons()
                st.snow()
                
                st.markdown("""
                    <div class='surprise-box'>
                        <h1>💫</h1>
                        <h3>A Wish For Us</h3>
                        <p>I wish for:</p>
                        <ul>
                            <li>✨ A chance to know you better</li>
                            <li>💫 Many beautiful conversations</li>
                            <li>💝 Laughter and joy together</li>
                            <li>🎯 Creating our first memories</li>
                            <li>🌈 A beautiful beginning</li>
                        </ul>
                    </div>
                """, unsafe_allow_html=True)
        
        # Virtual love notes
        st.markdown("---")
        st.markdown("<h3 style='color: white;'>💌 Virtual Love Notes</h3>", unsafe_allow_html=True)
        
        notes = [
            "💕 Thinking of you makes me smile",
            "🌟 You seem absolutely wonderful",
            "🌸 Can't wait to know you more",
            "💫 You make my heart flutter",
            "✨ Every chat with you is special"
        ]
        
        cols = st.columns(3)
        for i, note in enumerate(notes[:3]):
            with cols[i]:
                if st.button(f"Open Note {i+1}", key=f"note_{i}"):
                    st.info(note)
    
    # Tab 4: Why I Like You (Updated)
    with tab4:
        st.markdown("""
            <h2 style='text-align: center; color: white;'>💝 Things I Already Like About You</h2>
        """, unsafe_allow_html=True)
        
        # Things you notice about her
        reasons = [
            "Your smile - it's beautiful",
            "The way you text",
            "Your sense of humor",
            "You seem kind-hearted",
            "Your energy and vibe",
            "The way you make me nervous (in a good way!)",
            "You're interesting to talk to",
            "Your style",
            "You seem genuine",
            "The way you laugh",
            "Your passion for things you love",
            "You're unique",
            "The way you think",
            "You're easy to talk to",
            "Your dreams and ambitions",
            "You make me want to be better",
            "Your positivity",
            "The little things you notice",
            "You're special",
            "You exist 💕"
        ]
        
        # Display reasons
        if 'reason_index' not in st.session_state:
            st.session_state.reason_index = 5
        
        for i in range(min(st.session_state.reason_index, len(reasons))):
            st.markdown(f"""
                <div style='background: rgba(255,255,255,0.9); padding: 10px; 
                          border-radius: 10px; margin: 5px 0; text-align: center;'>
                    {i+1}. {reasons[i]} ❤️
                </div>
            """, unsafe_allow_html=True)
        
        if st.session_state.reason_index < len(reasons):
            if st.button("Show me more reasons 💕"):
                st.session_state.reason_index += 5
                st.rerun()
        else:
            st.success("And I'm sure there are many more to discover! 💖")
    
    # Tab 5: First Date Ideas (NEW)
    with tab5:
        st.markdown("""
            <h2 style='text-align: center; color: white;'>🎯 Pick Our First Adventure!</h2>
        """, unsafe_allow_html=True)
        
        # Date ideas
        date_ideas = [
            {
                "emoji": "☕",
                "title": "Coffee Date",
                "description": "Cozy café, warm drinks, and getting to know each other",
                "vibe": "Cozy & Casual"
            },
            {
                "emoji": "🎳",
                "title": "Bowling Night",
                "description": "Friendly competition, laughs, and fun",
                "vibe": "Fun & Active"
            },
            {
                "emoji": "🎬",
                "title": "Movie Night",
                "description": "Snuggling up with popcorn and a good film",
                "vibe": "Relaxed & Romantic"
            },
            {
                "emoji": "🌳",
                "title": "Park Picnic",
                "description": "Beautiful weather, good food, and great company",
                "vibe": "Romantic & Outdoor"
            },
            {
                "emoji": "🍜",
                "title": "Dinner Date",
                "description": "Trying new food and sharing stories",
                "vibe": "Classic & Special"
            },
            {
                "emoji": "🎨",
                "title": "Paint & Sip",
                "description": "Getting creative together",
                "vibe": "Creative & Fun"
            }
        ]
        
        # Display date ideas
        for idea in date_ideas:
            col1, col2 = st.columns([1, 3])
            with col1:
                st.markdown(f"<h1 style='text-align: center;'>{idea['emoji']}</h1>", unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                    <div style='background: rgba(255,255,255,0.9); padding: 15px; 
                              border-radius: 10px; margin: 5px 0;'>
                        <h3 style='margin: 0;'>{idea['title']}</h3>
                        <p style='margin: 5px 0;'>{idea['description']}</p>
                        <p style='margin: 0; font-size: 14px;'>✨ {idea['vibe']}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            if st.button(f"Pick This! 💕", key=idea['title']):
                st.balloons()
                st.success(f"Great choice! Can't wait for our {idea['title']}! 🎉")
        
        # Custom date idea
        st.markdown("---")
        st.markdown("<h3 style='color: white;'>💭 Suggest Your Own Idea</h3>", unsafe_allow_html=True)
        custom_date = st.text_input("What would be your perfect first date?")
        if custom_date:
            st.success(f"✨ {custom_date} sounds perfect! Let's make it happen!")
    
    # Footer with love meter
    st.markdown("---")
    
    # Interactive excitement meter
    st.markdown("<h3 style='text-align: center; color: white;'>💫 How excited am I to meet you?</h3>", unsafe_allow_html=True)
    
    excitement_level = st.slider("", 0, 100, 100, disabled=True, label_visibility="collapsed")
    st.progress(1.0)
    st.markdown("<p style='text-align: center; color: white; font-size: 20px;'>INFINITY% 💖</p>", unsafe_allow_html=True)
    
    # Secret message reveal
    with st.expander("🔐 Click for a Secret Message"):
        st.markdown("""
            <div style='text-align: center; font-size: 24px; color: #ff4d6d;'>
                I can't wait to start creating memories with you.<br>
                You're special. 💕
            </div>
        """, unsafe_allow_html=True)