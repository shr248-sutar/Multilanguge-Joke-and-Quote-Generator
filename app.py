# app.py
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import random

# ----------------------------
# Streamlit config
# ----------------------------
st.set_page_config(page_title="😂 Education Joke Generator Agent", layout="wide")

theme = st.sidebar.radio("Theme", ["Light", "Dark"])
if theme == "Dark":
    st.markdown("""
        <style>
        .stApp { background-color: #111; color:#fff; }
        .stTextInput > div > div > input, textarea { background-color:#222; color:#fff; }
        .stButton button { background-color:#333; color:#fff; border-radius:8px; }
        select, option { background-color:#222 !important; color:#fff !important; }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stApp { background-color: #fff; color:#000; }
        .stTextInput > div > div > input, textarea { background-color:#f7f7f7; color:#000; }
        .stButton button { background-color:#eaeaea; color:#000; border-radius:8px; }
        </style>
    """, unsafe_allow_html=True)

# ----------------------------
# Safety Agent
# ----------------------------
def safety_agent(joke):
    banned_words = ["kill", "dead", "suicide", "hate", "violence"]
    if any(word in joke.lower() for word in banned_words):
        return "⚠️ Joke blocked due to unsafe content. Try again!"
    return joke

# ----------------------------
# Joke Database
# ----------------------------
jokes = {
    "School Life": {
        "Normal": [
            "Why did the student bring a cookie to class? To get a sweet grade.",
            "I brought a magnet to attract good grades.",
            "I brought a mirror to see if I’m learning.",
            "Why did the student carry a ruler to bed? To see how long he slept!",
            "Why don’t school buses ever get tired? They come with students for energy!",
            "Why did the classroom floor always look clean? The students swept through it!",
            "I always do my homework… eventually."
        ],
        "Motivational": [
            "Even on tough school days, your effort counts!",
            "Every little step in class helps you succeed tomorrow!",
            "Keep trying—you’ll get better every day!",
            "Mistakes are proof that you are learning!",
            "Believe in yourself and ace that test!",
            "Every question answered is a step closer to success!",
            "Small wins in class lead to big victories later!"
        ],
        "Sarcastic": [
            "I always finish my homework… 5 minutes before the teacher collects it.",
            "Sure, because doing homework is my favorite thing…",
            "Nothing says fun like algebra on a Monday morning.",
            "Why study? Sleep is clearly more important.",
            "Oh joy, a group project with strangers.",
            "Because waking up early for school is my dream.",
            "Calculators exist, but mental math is better… said no one."
        ],
        "Dark": [
            "Sometimes homework feels endless.",
            "My math book is sad because its problems never end.",
            "My homework is like a ghost—it haunts me forever",
            "Lost my pencil again… it’s a tragedy.",
            "The cafeteria food may haunt your dreams.",
            "Even the bell sounds terrifying sometimes.",
            "When the teacher smiles, beware."
        ],
        "Kid-Friendly": [
            "Why did the student take a nap? To be fully recharged!",
            "Learning is fun when you bring a smile!",
            "School is more fun with friends!",
            "Homework can be an adventure!",
            "Reading books takes you to magical places!",
            "Math puzzles are brain workouts!",
            "Science experiments are like magic!"
        ]
    },

    "Teachers": {
        "Normal": [
            "Why do teachers love books? They always have good stories!",
            "Why do teachers carry rulers? To keep students in line!",
            "The history teacher broke up with the calendar because of too many dates.",
            "They always have a plan ready for class.",
            "The science teacher loved plants because they had potential energy",
            "They love seeing students succeed.",
            "A teacher’s smile can brighten the classroom."
        ],
        "Motivational": [
            "Teachers inspire minds every day!",
            "Every lesson plants seeds of knowledge.",
            "Teachers help students shine brighter!",
            "Encouragement makes learning magical.",
            "Great teachers change the world one student at a time!",
            "Keep learning; teachers believe in you!",
            "Your hard work makes teachers proud!"
        ],
        "Sarcastic": [
            "Sure, I love grading papers… said no teacher ever.",
            "I love it when teachers say, “This won’t be on the test”—and it is.",
            "The teacher said, “Don’t copy,” but also “Work together.” Confusing.",
            "Because teaching is a walk in the park… not.",
            "Homework, my favorite pastime.",
            "Group projects? The best part of my day…",
            "I love quizzes… because surprises are my favorite form of panic.."
        ],
        "Dark": [
            "Even teachers have rough days.",
            "Sometimes the staff room feels like a haunted house.",
            "My teacher said, “You can do it!” right before assigning impossible homework.",
            "Missed deadlines haunt them too.",
            "Sometimes lessons go terribly wrong.",
            "Chaos can strike the classroom unexpectedly.",
            "Even the chalkboard seems scary sometimes."
        ],
        "Kid-Friendly": [
            "Teachers make learning super fun!",
            "Thanks to teachers, school is awesome!",
            "They tell amazing stories!",
            "Teachers help you discover cool facts!",
            "They make math and science exciting!",
            "They always encourage you to try!",
            "Teachers are your learning superheroes!"
        ]
    },

    "Exams & Tests": {
        "Normal": [
            "I used a highlighter to mark my mistakes… before making them.",
            "I wrote my answers and then prayed for extra credit",
            "Exams are like lemons—they make students sour!",
            "I brought a snack to my test to fuel my brain.",
            "I tried to finish the paper… but the paper finished me first.",
            "I asked my neighbor for answers… and got more confused.",
            "Why did the student take a magnifying glass? To make the answers bigger!"
        ],
        "Motivational": [
            "Every exam is an opportunity to shine!",
            "Stay calm and show what you know!",
            "Believe in yourself, you’ve prepared for this!",
            "Every question you answer is a step forward!",
            "Even tough exams are just learning experiences!",
            "You can do it—stay confident!",
            "Mistakes are chances to improve!"
        ],
        "Sarcastic": [
            "Another test? Just what I needed to enjoy my weekend.",
            "Because memorizing facts is thrilling.",
            "Nothing like 3 hours of stress to start the day.",
            "I bring coffee to stay awake… only to realize I studied the wrong topic.",
            "Pop quiz? Fantastic… just what I wanted.",
            "I read the question carefully… just to misunderstand it perfectly.",
            "I love feeling panicked at the last minute."
        ],
        "Dark": [
            "Exams feel like a horror movie sometimes.",
            "The clock ticks like a monster during tests.",
            "All-night cramming is terrifying.",
            "Pencils seem to scream silently.",
            "The exam hall feels haunted.",
            "I studied all night… only to realize the test hates me.",
            "My pencil broke, so naturally, my grade did too."
        ],
        "Kid-Friendly": [
            "Exams are puzzles you can solve!",
            "Try your best and have fun answering!",
            "Every question is a new challenge!",
            "Think like a detective and solve it!",
            "Counting answers is part of the fun!",
            "Stay calm and do your best!",
            "Learning helps you win the game of exams!"
        ]
    },
    
     "Computer / IT": {
        "Normal": [
            "I tried to Ctrl+Z my mistake, but life doesn’t work like that.",
            "I updated my brain like I update my software.",
            "I asked the computer to calculate happiness… got an error.",
            "Why was the keyboard tired? Too many strokes.",
            "I opened 50 tabs and now my brain has a 404 error.",
            "Why do computers always sing? Because they have a lot of bytes.",
            "Why did the monitor go on a diet? It had too many pixels!"
        ],
        "Motivational": [
            "Keep coding, every bug is a lesson!",
            "Debugging makes you stronger every time!",
            "Every line of code brings you closer to mastery!",
            "Even errors teach you new skills!",
            "Stay curious—technology is evolving!",
            "Each program you write improves your logic!",
            "Your effort today will build tomorrow's software!"
        ],
        "Sarcastic": [
            "My code works… until the teacher runs it.",
            "Because infinite loops are sooo fun.",
            "Debugging is my cardio.",
            "Another bug? Fantastic…",
            "Compiling… my patience is building.",
            "Sure, I’ll spend 3 hours debugging… for 1 line of code to work..",
            "My laptop loves to freeze… especially during deadlines.."
        ],
        "Dark": [
            "I tried to debug life… ended up causing more errors.",
            "My code works on my computer… not in reality.",
            "All-nighters in front of a monitor are scary.",
            "Viruses creep silently until attack time.",
            "DMy laptop froze, just like my brain during deadlines.",
            "The server went down… along with my dreams.",
            "I tried to restart my life… but there was no Ctrl+Alt+Del.."
        ],
        "Kid-Friendly": [
            "Computers can be your fun helpers!",
            "Typing games make you fast and smart!",
            "Coding is like magic, but with letters!",
            "Robots are friends made from computers!",
            "Every click can create something new!",
            "Learn computers, explore the digital world!",
            "Playing with code is like solving puzzles!"
        ]
    },

    # New category: History
    "History": {
        "Normal": [
            "The history book looked worried—it had too many dates.",
            "Why did the king go to school? To improve his reign!",
            "History is full of exciting stories.",
            "The archaeologist found laughter buried in old ruins.",
            "The history book looked nervous because it had too many dates.",
            "History teachers love to tell tall tales.",
            "Learning the past helps us understand today."
        ],
        "Motivational": [
            "Every lesson from the past can guide the future!",
            "Even old mistakes can teach new wisdom!",
            "History shows that persistence pays off!",
            "Learn from great leaders and achievers!",
            "Knowledge of history empowers you!",
            "The past is a treasure trove of lessons!",
            "History is your roadmap to success!"
        ],
        "Sarcastic": [
            "History is fun… if you enjoy memorizing things that already happened..",
            "Another date to remember… thrilling!",
            "History tests are like time machines to stress.",
            "History: proving that humans have been making mistakes forever.",
            "Kings and queens are my favorite pen pals.",
            "Historic events? More like historic headaches.",
            "I wanted to rewrite history… but the teacher graded it first.."
        ],
        "Dark": [
            "History repeats itself… just like my failures.",
            "Plagues and wars haunted societies.",
            "Past mistakes sometimes repeat themselves.",
            "My timeline collapsed, just like my motivation.",
            "Even monuments have stories of tragedy.",
            "I asked the past for advice… it laughed at me",
            "Sometimes the past casts a long shadow."
        ],
        "Kid-Friendly": [
            "History is full of cool stories!",
            "Kings, queens, and castles make fun tales!",
            "Discover adventures from long ago!",
            "Ancient mysteries are fun to explore!",
            "Learning about the past is like a time machine!",
            "Heroes from history can inspire you!",
            "History is like a giant storybook!"
        ]
    },

    # New category: Geography
    "Geography": {
        "Normal": [
            "Why don’t mountains get cold? They wear snow caps!",
            "I tried drawing mountains, but they looked like triangles with attitude",
            "Maps always know where you’re going.",
            "I brought a compass, but it just spun in circles.",
            "Oceans are salty, just like my exam results.",
            "Countries never win arguments; they border too much.",
            "I tried to climb Everest in my dreams, but my pillow was too soft."
        ],
        "Motivational": [
            "Exploring the world broadens your mind!",
            "Every mountain climbed is a victory!",
            "Travel the world through learning!",
            "Maps guide you to new adventures!",
            "Rivers teach patience and flow!",
            "Discover new places, discover yourself!",
            "Geography opens doors to global knowledge!"
        ],
        "Sarcastic": [
            "Oh yes, I love memorizing rivers and mountains.",
            "Oh great, another river to memorize."
            "My compass broke, so I’m officially lost in life.",
            "I looked at the map and realized I have no direction in life.",
            "I tried to explore the world, but the world ignored me.",
            "The Earth rotates, but my grades are stuck in the past.",
            "Rivers changing course? Exciting… not really."
        ],
        "Dark": [
            "Sometimes maps show how vast and lonely the world can be.",
            "I looked at the ocean and realized my motivation sank.",
            "Deserts are empty… like my brain during tests.",
            "Earthquakes remind us nature is powerful.",
            "Storms make geography lessons spooky.",
            "Some terrain is dangerous to explore.",
            "The earth hides secrets we may never know."
        ],
        "Kid-Friendly": [
            "Mountains are like giant playgrounds!",
            "Oceans wave hello to everyone!",
            "Maps can take you anywhere you imagine!",
            "Rivers are nature’s water slides!",
            "Discovering new places is an adventure!",
            "Planets, lakes, and forests are fun to explore!",
            "Geography makes the world exciting!"
        ]
    },

    "Science": {
        "Normal": [
            "The science teacher loved plants because they had potential energy.",
            "Why was the physics book so smart? It had all the solutions!",
            "Why did the scientist take a ladder? High-level experiments!",
            "Why do chemists love jokes? They get a reaction!",
            "Why did the plant go to school? To improve its roots!"
            "Why did the robot go to school? It had too many bytes!",
            "Why did the lab notebook look proud? It had all the experiments in order!"
        ],
        "Motivational": [
            "Curiosity leads to amazing discoveries!",
            "Experiments teach lessons every day!",
            "Never stop exploring, science is fun!",
            "Every failure is a step to success!",
            "Ask questions, get answers, grow smarter!",
            "Discovering is better than guessing!",
            "Learning science makes you a problem solver!"
        ],
        "Sarcastic": [
            "Nothing like a lab accident to brighten your day!",
            "Because learning about atoms is my favorite pastime.",
            "Experiments never go wrong… said no one.",
            "Physics formulas? My favorite bedtime story."
            "Another experiment failed? Shocking…"
            "Microscopes make everything look bigger, literally.",
            "Who needs sleep when you have science homework?"
        ],
        "Dark": [
            "Even a harmless chemical can be dangerous in the wrong hands."
          "Some experiments show the scary side of nature."
            "Chemical smells haunt the room.",
            "Even the microscope seems spooky at night.",
            "Lost a sample? Nightmare!",
            "The lab clock ticks like a horror movie.",
            "Science sometimes scares more than it teaches."
        ],
        "Kid-Friendly": [
            "Science is magic you can touch!",
            "Discover tiny worlds with microscopes!",
            "Mixing colors is like creating magic potions!",
            "Plants and animals are awesome to study!",
            "Experiments make learning fun!",
            "Robots are cool science friends!",
            "Science is full of fun surprises!"
        ]
    }
}

# ----------------------------
# Joke Agent
# ----------------------------
def joke_agent(category, tone):
    if "used_jokes" not in st.session_state:
        st.session_state.used_jokes = {}

    key = f"{category}_{tone}"
    if key not in st.session_state.used_jokes:
        st.session_state.used_jokes[key] = []

    available = [j for j in jokes[category][tone] if j not in st.session_state.used_jokes[key]]
    if not available:
        st.session_state.used_jokes[key] = []
        available = jokes[category][tone]

    chosen = random.choice(available)
    st.session_state.used_jokes[key].append(chosen)
    return chosen

# ----------------------------
# Generate Joke
# ----------------------------
def generate_joke(category, tone):
    joke = joke_agent(category, tone)
    joke = safety_agent(joke)
    return joke

# ----------------------------
# UI
# ----------------------------
st.title("😂 Joke Generator Agent")

categories = list(jokes.keys())
tones = ["Normal", "Motivational", "Sarcastic", "Dark", "Kid-Friendly"]

selected_category = st.selectbox("Choose joke category:", categories)
selected_tone = st.selectbox("Choose joke tone:", tones)

if st.button("Generate Joke 😂"):
    with st.spinner("Generating..."):
        joke = generate_joke(selected_category, selected_tone)
    st.success(joke)
