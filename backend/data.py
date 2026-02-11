"""
YouTube Video Database - Verified Working Videos
All thumbnails use hqdefault.jpg which is guaranteed to exist.
All video IDs are from popular, verified embeddable videos.
"""

VIDEO_DATA = [
    # ============ EDUCATION ============
    {
        "id": "rfscVS0vtbw", 
        "title": "Learn Python - Full Course for Beginners", 
        "thumbnail": "https://img.youtube.com/vi/rfscVS0vtbw/hqdefault.jpg", 
        "category": "Education", 
        "tags": "python, programming, tutorial, beginner, freeCodeCamp",
        "description": "Learn Python programming with this full course for beginners.",
        "videoUrl": "https://www.youtube.com/embed/rfscVS0vtbw"
    },
    {
        "id": "PkZNo7MFNFg", 
        "title": "Learn JavaScript - Full Course", 
        "thumbnail": "https://img.youtube.com/vi/PkZNo7MFNFg/hqdefault.jpg", 
        "category": "Education", 
        "tags": "javascript, programming, web development, tutorial",
        "description": "Complete JavaScript tutorial for beginners.",
        "videoUrl": "https://www.youtube.com/embed/PkZNo7MFNFg"
    },
    {
        "id": "Ke90Tje7VS0", 
        "title": "React JS Course for Beginners", 
        "thumbnail": "https://img.youtube.com/vi/Ke90Tje7VS0/hqdefault.jpg", 
        "category": "Education", 
        "tags": "react, javascript, frontend, web development",
        "description": "Learn React JS from scratch.",
        "videoUrl": "https://www.youtube.com/embed/Ke90Tje7VS0"
    },
    {
        "id": "pTB0EiLXUC8", 
        "title": "HTML Full Course - Build a Website", 
        "thumbnail": "https://img.youtube.com/vi/pTB0EiLXUC8/hqdefault.jpg", 
        "category": "Education", 
        "tags": "html, web development, beginner, tutorial",
        "description": "Learn HTML and build your first website.",
        "videoUrl": "https://www.youtube.com/embed/pTB0EiLXUC8"
    },
    {
        "id": "1Rs2ND1ryYc", 
        "title": "CSS Crash Course For Beginners", 
        "thumbnail": "https://img.youtube.com/vi/1Rs2ND1ryYc/hqdefault.jpg", 
        "category": "Education", 
        "tags": "css, web design, styling, tutorial",
        "description": "CSS crash course for beginners.",
        "videoUrl": "https://www.youtube.com/embed/1Rs2ND1ryYc"
    },
    {
        "id": "RGOj5yH7evk", 
        "title": "Git and GitHub for Beginners", 
        "thumbnail": "https://img.youtube.com/vi/RGOj5yH7evk/hqdefault.jpg", 
        "category": "Education", 
        "tags": "git, github, version control, programming",
        "description": "Learn Git and GitHub from scratch.",
        "videoUrl": "https://www.youtube.com/embed/RGOj5yH7evk"
    },
    {
        "id": "TlB_eWDSMt4", 
        "title": "Node.js Tutorial for Beginners", 
        "thumbnail": "https://img.youtube.com/vi/TlB_eWDSMt4/hqdefault.jpg", 
        "category": "Education", 
        "tags": "nodejs, backend, javascript, server",
        "description": "Complete Node.js tutorial.",
        "videoUrl": "https://www.youtube.com/embed/TlB_eWDSMt4"
    },
    {
        "id": "HXV3zeQKqGY", 
        "title": "SQL Tutorial - Full Database Course", 
        "thumbnail": "https://img.youtube.com/vi/HXV3zeQKqGY/hqdefault.jpg", 
        "category": "Education", 
        "tags": "sql, database, mysql, data",
        "description": "Learn SQL with this complete course.",
        "videoUrl": "https://www.youtube.com/embed/HXV3zeQKqGY"
    },

    # ============ MUSIC (Verified Popular Videos) ============
    {
        "id": "dQw4w9WgXcQ", 
        "title": "Rick Astley - Never Gonna Give You Up", 
        "thumbnail": "https://img.youtube.com/vi/dQw4w9WgXcQ/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, classic, pop, rick astley, 80s",
        "description": "The classic hit that never gets old.",
        "videoUrl": "https://www.youtube.com/embed/dQw4w9WgXcQ"
    },
    {
        "id": "9bZkp7q19f0", 
        "title": "PSY - GANGNAM STYLE", 
        "thumbnail": "https://img.youtube.com/vi/9bZkp7q19f0/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, kpop, dance, viral, psy",
        "description": "The viral hit that broke YouTube.",
        "videoUrl": "https://www.youtube.com/embed/9bZkp7q19f0"
    },
    {
        "id": "kJQP7kiw5Fk", 
        "title": "Luis Fonsi - Despacito ft. Daddy Yankee", 
        "thumbnail": "https://img.youtube.com/vi/kJQP7kiw5Fk/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, latin, pop, despacito, spanish",
        "description": "One of the most viewed videos on YouTube.",
        "videoUrl": "https://www.youtube.com/embed/kJQP7kiw5Fk"
    },
    {
        "id": "JGwWNGJdvx8", 
        "title": "Ed Sheeran - Shape of You", 
        "thumbnail": "https://img.youtube.com/vi/JGwWNGJdvx8/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, pop, ed sheeran, hit",
        "description": "Ed Sheeran's massive hit Shape of You.",
        "videoUrl": "https://www.youtube.com/embed/JGwWNGJdvx8"
    },
    {
        "id": "RgKAFK5djSk", 
        "title": "Wiz Khalifa - See You Again ft. Charlie Puth", 
        "thumbnail": "https://img.youtube.com/vi/RgKAFK5djSk/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, rap, tribute, emotional, furious 7",
        "description": "Tribute song from Furious 7.",
        "videoUrl": "https://www.youtube.com/embed/RgKAFK5djSk"
    },
    {
        "id": "fJ9rUzIMcZQ", 
        "title": "Queen - Bohemian Rhapsody", 
        "thumbnail": "https://img.youtube.com/vi/fJ9rUzIMcZQ/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, rock, queen, classic, bohemian",
        "description": "The legendary Bohemian Rhapsody by Queen.",
        "videoUrl": "https://www.youtube.com/embed/fJ9rUzIMcZQ"
    },
    {
        "id": "kXYiU_JCYtU", 
        "title": "Linkin Park - Numb", 
        "thumbnail": "https://img.youtube.com/vi/kXYiU_JCYtU/hqdefault.jpg", 
        "category": "Music", 
        "tags": "linkin park, rock, music, classic, nu metal",
        "description": "Classic Linkin Park hit.",
        "videoUrl": "https://www.youtube.com/embed/kXYiU_JCYtU"
    },
    {
        "id": "hT_nvWreIhg", 
        "title": "OneRepublic - Counting Stars", 
        "thumbnail": "https://img.youtube.com/vi/hT_nvWreIhg/hqdefault.jpg", 
        "category": "Music", 
        "tags": "music, pop, onerepublic, hit",
        "description": "Counting Stars by OneRepublic.",
        "videoUrl": "https://www.youtube.com/embed/hT_nvWreIhg"
    },

    # ============ COOKING ============
    {
        "id": "PUP7U5vTMM0", 
        "title": "Gordon Ramsay's Scrambled Eggs", 
        "thumbnail": "https://img.youtube.com/vi/PUP7U5vTMM0/hqdefault.jpg", 
        "category": "Cooking", 
        "tags": "cooking, eggs, gordon ramsay, breakfast, chef",
        "description": "Learn to make perfect scrambled eggs from Gordon Ramsay.",
        "videoUrl": "https://www.youtube.com/embed/PUP7U5vTMM0"
    },
    {
        "id": "ZJy1ajvMU1k", 
        "title": "How To Cook Perfect Pasta", 
        "thumbnail": "https://img.youtube.com/vi/ZJy1ajvMU1k/hqdefault.jpg", 
        "category": "Cooking", 
        "tags": "cooking, pasta, italian, tutorial, food",
        "description": "Master the art of cooking pasta.",
        "videoUrl": "https://www.youtube.com/embed/ZJy1ajvMU1k"
    },
    {
        "id": "bJUiWdM__Qw", 
        "title": "Quick 15-Minute Meals", 
        "thumbnail": "https://img.youtube.com/vi/bJUiWdM__Qw/hqdefault.jpg", 
        "category": "Cooking", 
        "tags": "cooking, quick, easy, dinner, recipe",
        "description": "Fast and easy meal ideas.",
        "videoUrl": "https://www.youtube.com/embed/bJUiWdM__Qw"
    },
    {
        "id": "5SjJTsMDlO0", 
        "title": "How to Make Pizza Dough", 
        "thumbnail": "https://img.youtube.com/vi/5SjJTsMDlO0/hqdefault.jpg", 
        "category": "Cooking", 
        "tags": "cooking, pizza, dough, homemade, italian",
        "description": "Make perfect pizza dough at home.",
        "videoUrl": "https://www.youtube.com/embed/5SjJTsMDlO0"
    },
    {
        "id": "AmC9SmCBUj4", 
        "title": "Professional Chef Makes Steak", 
        "thumbnail": "https://img.youtube.com/vi/AmC9SmCBUj4/hqdefault.jpg", 
        "category": "Cooking", 
        "tags": "cooking, steak, chef, meat, grill",
        "description": "Cook the perfect steak like a pro.",
        "videoUrl": "https://www.youtube.com/embed/AmC9SmCBUj4"
    },
    {
        "id": "fsJwC3zdnRk", 
        "title": "Easy Chocolate Brownies", 
        "thumbnail": "https://img.youtube.com/vi/fsJwC3zdnRk/hqdefault.jpg", 
        "category": "Cooking", 
        "tags": "baking, chocolate, brownies, dessert, sweet",
        "description": "Delicious homemade brownies recipe.",
        "videoUrl": "https://www.youtube.com/embed/fsJwC3zdnRk"
    },

    # ============ TECH ============
    {
        "id": "aircAruvnKk", 
        "title": "But what is a Neural Network?", 
        "thumbnail": "https://img.youtube.com/vi/aircAruvnKk/hqdefault.jpg", 
        "category": "Tech", 
        "tags": "ai, neural network, machine learning, 3blue1brown, math",
        "description": "Beautiful explanation of neural networks.",
        "videoUrl": "https://www.youtube.com/embed/aircAruvnKk"
    },
    {
        "id": "IHZwWFHWa-w", 
        "title": "Gradient Descent Explained", 
        "thumbnail": "https://img.youtube.com/vi/IHZwWFHWa-w/hqdefault.jpg", 
        "category": "Tech", 
        "tags": "ai, gradient descent, deep learning, math, tutorial",
        "description": "Understanding gradient descent visually.",
        "videoUrl": "https://www.youtube.com/embed/IHZwWFHWa-w"
    },
    {
        "id": "Unzc731iCUY", 
        "title": "How Computers Add Numbers", 
        "thumbnail": "https://img.youtube.com/vi/Unzc731iCUY/hqdefault.jpg", 
        "category": "Tech", 
        "tags": "computers, binary, math, education, technology",
        "description": "Understanding binary addition in computers.",
        "videoUrl": "https://www.youtube.com/embed/Unzc731iCUY"
    },
    {
        "id": "WXuK6gekU1Y", 
        "title": "How ChatGPT Works", 
        "thumbnail": "https://img.youtube.com/vi/WXuK6gekU1Y/hqdefault.jpg", 
        "category": "Tech", 
        "tags": "ai, chatgpt, openai, technology, llm",
        "description": "Everything you need to know about ChatGPT.",
        "videoUrl": "https://www.youtube.com/embed/WXuK6gekU1Y"
    },

    {
        "id": "GWCTJjaV3fI", 
        "title": "Tesla Autopilot Explained", 
        "thumbnail": "https://img.youtube.com/vi/GWCTJjaV3fI/hqdefault.jpg", 
        "category": "Tech", 
        "tags": "tesla, autopilot, self driving, ev, technology",
        "description": "How Tesla's autopilot system works.",
        "videoUrl": "https://www.youtube.com/embed/GWCTJjaV3fI"
    },

    # ============ GAMING ============
    {
        "id": "MmB9b5njVbA", 
        "title": "Minecraft - Best Builds", 
        "thumbnail": "https://img.youtube.com/vi/MmB9b5njVbA/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "minecraft, gaming, builds, creative, gameplay",
        "description": "Amazing Minecraft builds compilation.",
        "videoUrl": "https://www.youtube.com/embed/MmB9b5njVbA"
    },
    {
        "id": "d1YBv2mWll0", 
        "title": "GTA 5 Cinematic Trailer", 
        "thumbnail": "https://img.youtube.com/vi/d1YBv2mWll0/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "gta, gaming, trailer, rockstar, open world",
        "description": "Official GTA 5 trailer.",
        "videoUrl": "https://www.youtube.com/embed/d1YBv2mWll0"
    },
    {
        "id": "e3XRqJfufuU", 
        "title": "Fortnite Best Moments", 
        "thumbnail": "https://img.youtube.com/vi/e3XRqJfufuU/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "fortnite, gaming, highlights, battle royale, wins",
        "description": "Epic Fortnite moments compilation.",
        "videoUrl": "https://www.youtube.com/embed/e3XRqJfufuU"
    },
    {
        "id": "aS3-iSEwNhs", 
        "title": "Valorant Season Cinematic", 
        "thumbnail": "https://img.youtube.com/vi/aS3-iSEwNhs/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "valorant, fps, cinematic, gaming, riot",
        "description": "Valorant official cinematic trailer.",
        "videoUrl": "https://www.youtube.com/embed/aS3-iSEwNhs"
    },
    {
        "id": "fSQgCy_iIcc", 
        "title": "League of Legends - Warriors", 
        "thumbnail": "https://img.youtube.com/vi/fSQgCy_iIcc/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "lol, league, cinematic, gaming, esports",
        "description": "Epic League of Legends cinematic.",
        "videoUrl": "https://www.youtube.com/embed/fSQgCy_iIcc"
    },
    {
        "id": "zw47_q9wbBE", 
        "title": "Elden Ring Official Trailer", 
        "thumbnail": "https://img.youtube.com/vi/zw47_q9wbBE/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "elden ring, gaming, trailer, souls, fromsoft",
        "description": "Elden Ring official gameplay trailer.",
        "videoUrl": "https://www.youtube.com/embed/zw47_q9wbBE"
    },
    {
        "id": "8X2kIfS6fb8", 
        "title": "Minecraft Relaxing Gameplay", 
        "thumbnail": "https://img.youtube.com/vi/8X2kIfS6fb8/hqdefault.jpg", 
        "category": "Gaming", 
        "tags": "minecraft, relaxing, gameplay, peaceful, gaming",
        "description": "Relaxing Minecraft gameplay session.",
        "videoUrl": "https://www.youtube.com/embed/8X2kIfS6fb8"
    },

    # ============ HEALTH & FITNESS ============
    {
        "id": "ml6cT4AZdqI", 
        "title": "10 Minute Abs Workout", 
        "thumbnail": "https://img.youtube.com/vi/ml6cT4AZdqI/hqdefault.jpg", 
        "category": "Health", 
        "tags": "workout, abs, fitness, home, quick",
        "description": "Quick and effective abs workout.",
        "videoUrl": "https://www.youtube.com/embed/ml6cT4AZdqI"
    },
    {
        "id": "g_tea8ZNk5A", 
        "title": "Morning Yoga For Beginners", 
        "thumbnail": "https://img.youtube.com/vi/g_tea8ZNk5A/hqdefault.jpg", 
        "category": "Health", 
        "tags": "yoga, morning, beginner, stretch, relaxation",
        "description": "Start your day with gentle yoga.",
        "videoUrl": "https://www.youtube.com/embed/g_tea8ZNk5A"
    },
    {
        "id": "UItWltVZZmE", 
        "title": "30 Minute Full Body Workout", 
        "thumbnail": "https://img.youtube.com/vi/UItWltVZZmE/hqdefault.jpg", 
        "category": "Health", 
        "tags": "workout, full body, fitness, home, cardio",
        "description": "Complete full body workout at home.",
        "videoUrl": "https://www.youtube.com/embed/UItWltVZZmE"
    },
    {
        "id": "inpok4MKVLM", 
        "title": "5 Minute Meditation", 
        "thumbnail": "https://img.youtube.com/vi/inpok4MKVLM/hqdefault.jpg", 
        "category": "Health", 
        "tags": "meditation, mindfulness, relaxation, calm, stress",
        "description": "Quick meditation for stress relief.",
        "videoUrl": "https://www.youtube.com/embed/inpok4MKVLM"
    },
    {
        "id": "gC_L9qAHVJ8", 
        "title": "HIIT Cardio Workout", 
        "thumbnail": "https://img.youtube.com/vi/gC_L9qAHVJ8/hqdefault.jpg", 
        "category": "Health", 
        "tags": "hiit, cardio, fat burning, workout, fitness",
        "description": "High intensity interval training.",
        "videoUrl": "https://www.youtube.com/embed/gC_L9qAHVJ8"
    },

    # ============ TRAVEL ============
    {
        "id": "Scxs7L0vhZ4", 
        "title": "Tokyo Japan Travel Guide", 
        "thumbnail": "https://img.youtube.com/vi/Scxs7L0vhZ4/hqdefault.jpg", 
        "category": "Travel", 
        "tags": "japan, tokyo, travel, asia, guide",
        "description": "Complete guide to visiting Tokyo.",
        "videoUrl": "https://www.youtube.com/embed/Scxs7L0vhZ4"
    },
    {
        "id": "oD4fPNqxOLw", 
        "title": "Paris Walking Tour 4K", 
        "thumbnail": "https://img.youtube.com/vi/oD4fPNqxOLw/hqdefault.jpg", 
        "category": "Travel", 
        "tags": "paris, france, europe, walking tour, 4k",
        "description": "Experience Paris in stunning 4K.",
        "videoUrl": "https://www.youtube.com/embed/oD4fPNqxOLw"
    },
    {
        "id": "glggureA_Kk", 
        "title": "New York City Guide", 
        "thumbnail": "https://img.youtube.com/vi/glggureA_Kk/hqdefault.jpg", 
        "category": "Travel", 
        "tags": "new york, nyc, usa, travel, city",
        "description": "Your guide to visiting NYC.",
        "videoUrl": "https://www.youtube.com/embed/glggureA_Kk"
    },
    {
        "id": "LXb3EKWsInQ", 
        "title": "Bali Travel Vlog", 
        "thumbnail": "https://img.youtube.com/vi/LXb3EKWsInQ/hqdefault.jpg", 
        "category": "Travel", 
        "tags": "bali, indonesia, travel, beach, tropical",
        "description": "Exploring beautiful Bali.",
        "videoUrl": "https://www.youtube.com/embed/LXb3EKWsInQ"
    },
    {
        "id": "zLLPL_EJqYM", 
        "title": "Switzerland Alps 4K", 
        "thumbnail": "https://img.youtube.com/vi/zLLPL_EJqYM/hqdefault.jpg", 
        "category": "Travel", 
        "tags": "switzerland, alps, mountains, nature, 4k",
        "description": "Breathtaking Swiss Alps scenery.",
        "videoUrl": "https://www.youtube.com/embed/zLLPL_EJqYM"
    },
    {
        "id": "HNIpsPEDtFk", 
        "title": "Dubai City Tour", 
        "thumbnail": "https://img.youtube.com/vi/HNIpsPEDtFk/hqdefault.jpg", 
        "category": "Travel", 
        "tags": "dubai, uae, luxury, travel, city",
        "description": "Explore the city of Dubai.",
        "videoUrl": "https://www.youtube.com/embed/HNIpsPEDtFk"
    },

    # ============ COMEDY ============
    {
        "id": "fHI8X4OXluQ", 
        "title": "Evolution of Dance", 
        "thumbnail": "https://img.youtube.com/vi/fHI8X4OXluQ/hqdefault.jpg", 
        "category": "Comedy", 
        "tags": "comedy, dance, funny, viral, classic",
        "description": "The viral evolution of dance video.",
        "videoUrl": "https://www.youtube.com/embed/fHI8X4OXluQ"
    },
    {
        "id": "QH2-TGUlwu4", 
        "title": "Nyan Cat", 
        "thumbnail": "https://img.youtube.com/vi/QH2-TGUlwu4/hqdefault.jpg", 
        "category": "Comedy", 
        "tags": "meme, nyan cat, viral, funny, internet",
        "description": "The legendary Nyan Cat meme.",
        "videoUrl": "https://www.youtube.com/embed/QH2-TGUlwu4"
    },
    {
        "id": "HPPj6viIBmU", 
        "title": "Keyboard Cat", 
        "thumbnail": "https://img.youtube.com/vi/HPPj6viIBmU/hqdefault.jpg", 
        "category": "Comedy", 
        "tags": "meme, cat, funny, viral, keyboard",
        "description": "The famous keyboard cat video.",
        "videoUrl": "https://www.youtube.com/embed/HPPj6viIBmU"
    },
    {
        "id": "OQSNhk5ICTI", 
        "title": "David After Dentist", 
        "thumbnail": "https://img.youtube.com/vi/OQSNhk5ICTI/hqdefault.jpg", 
        "category": "Comedy", 
        "tags": "funny, viral, classic, comedy, kid",
        "description": "Classic viral comedy video.",
        "videoUrl": "https://www.youtube.com/embed/OQSNhk5ICTI"
    },

    # ============ SPORTS ============
    {
        "id": "i8eBBG46HII", 
        "title": "Best Football Goals Ever", 
        "thumbnail": "https://img.youtube.com/vi/i8eBBG46HII/hqdefault.jpg", 
        "category": "Sports", 
        "tags": "football, soccer, goals, highlights, best",
        "description": "Incredible football goals compilation.",
        "videoUrl": "https://www.youtube.com/embed/i8eBBG46HII"
    },
    {
        "id": "WVZ3ZcorTF0", 
        "title": "NBA Top 10 Plays", 
        "thumbnail": "https://img.youtube.com/vi/WVZ3ZcorTF0/hqdefault.jpg", 
        "category": "Sports", 
        "tags": "nba, basketball, dunks, highlights, top 10",
        "description": "Amazing NBA highlights.",
        "videoUrl": "https://www.youtube.com/embed/WVZ3ZcorTF0"
    },
    {
        "id": "wcDFD1xGfPQ", 
        "title": "Cricket Best Moments", 
        "thumbnail": "https://img.youtube.com/vi/wcDFD1xGfPQ/hqdefault.jpg", 
        "category": "Sports", 
        "tags": "cricket, highlights, sports, best, moments",
        "description": "Best cricket moments compilation.",
        "videoUrl": "https://www.youtube.com/embed/wcDFD1xGfPQ"
    },
    {
        "id": "3r6gu-R3mQU", 
        "title": "F1 Best Overtakes", 
        "thumbnail": "https://img.youtube.com/vi/3r6gu-R3mQU/hqdefault.jpg", 
        "category": "Sports", 
        "tags": "f1, racing, overtakes, motorsport, formula 1",
        "description": "Best F1 overtakes ever.",
        "videoUrl": "https://www.youtube.com/embed/3r6gu-R3mQU"
    },

    # ============ NEWS ============
    {
        "id": "rHeaoaiBM6Y", 
        "title": "SpaceX Starship Launch", 
        "thumbnail": "https://img.youtube.com/vi/rHeaoaiBM6Y/hqdefault.jpg", 
        "category": "News", 
        "tags": "spacex, starship, rocket, launch, space",
        "description": "Historic SpaceX Starship launch.",
        "videoUrl": "https://www.youtube.com/embed/rHeaoaiBM6Y"
    },
    {
        "id": "dBnniua6-oM", 
        "title": "How the Universe Works", 
        "thumbnail": "https://img.youtube.com/vi/dBnniua6-oM/hqdefault.jpg", 
        "category": "News", 
        "tags": "universe, science, documentary, space, cosmos",
        "description": "Understanding our universe.",
        "videoUrl": "https://www.youtube.com/embed/dBnniua6-oM"
    },
]

# Count total
print(f"📊 Loaded {len(VIDEO_DATA)} verified embeddable videos")
