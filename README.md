# 🐦 Twitter-Scale DB Simulation 🚀  
**A hands-on mini project demonstrating real-world database scaling patterns** using **FastAPI + SQLite sharding**!

---

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite)
![SystemDesign](https://img.shields.io/badge/System%20Design-20232A?style=for-the-badge&logo=databricks)


## 🧱 Overview  

This project simulates how massive platforms like **Twitter** handle **billions of users and tweets** efficiently by dividing (sharding) their database horizontally.  

Each user’s data is stored in a different **database shard**, based on a partition key (like `user_id`).  
When you query for all tweets, the system performs a **cross-shard query** to merge data from all shards! 💥  

🎯 **Goal:**  
Learn and visualize **scalable database design** using:
- 🧩 Partition keys  
- 🧠 Shard management  
- 🌍 Cross-shard queries  
- ⚙️ Eventual consistency simulation  

---

## 📁 Folder Structure  

twitter-scale-db-simulation/
│
├── app/
│ ├── main.py # 🚀 FastAPI main entry point
│ ├── db/
│ │ ├── shard_manager.py # 🧠 Handles shard connections
│ │ ├── shard_1.db # 🧱 Database Shard 1
│ │ ├── shard_2.db # 🧱 Database Shard 2
│ │ └── shard_3.db # 🧱 Database Shard 3
│ ├── models/
│ │ └── tweet.py # 🗃️ Tweet data model (Pydantic)
│ ├── services/
│ │ └── tweet_service.py # ⚙️ Logic for storing & fetching tweets
│ └── utils/
│ └── consistency.py # ⏳ Simulates replica sync delays
│
├── requirements.txt # 📦 Project dependencies
└── README.md # 📘 Documentation (this file)

yaml
Copy code

---

## ⚙️ Setup & Run  

### 🧩 1️⃣ Create a virtual environment  
```bash
python -m venv .venv
.venv\Scripts\activate
🧸 2️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
🪄 3️⃣ Start the FastAPI app
bash
Copy code
uvicorn app.main:app --reload
✅ Open your browser at → http://127.0.0.1:8000/docs
You’ll see the interactive Swagger UI! 🎨

💾 API Endpoints
Method	Endpoint	Description	Example
POST	/tweet	✍️ Add a new tweet	{ "user_id": 101, "content": "Hello Twitter!" }
GET	/tweet/{user_id}	🔍 Get tweets by user	/tweet/101
GET	/tweets/all	🌍 Fetch tweets from all shards	/tweets/all

🔮 How It Works
🧠 Shard Selection
Each tweet is stored based on the user’s ID:

ini
Copy code
shard_index = (user_id % 3) + 1
So:

User 101 → goes to shard_2.db

User 202 → goes to shard_3.db

User 303 → goes to shard_1.db

💡 This ensures load balancing across shards!

🌍 Cross-Shard Query
When you hit /tweets/all, the app:

Connects to all three shards 🧱🧱🧱

Fetches tweets from each one

Merges everything into a single JSON response 🪄

⏳ Consistency Simulation
A small random delay (0.1s – 1.0s) simulates eventual consistency —
just like real distributed systems waiting for data replication to catch up! 🕰️

🧠 Example Output
✅ Add Tweets
bash
Copy code
curl -X POST http://127.0.0.1:8000/tweet -H "Content-Type: application/json" -d "{\"user_id\":101,\"content\":\"Hello Twitter Simulation!\"}"
🌍 Fetch All Tweets
bash
Copy code
curl http://127.0.0.1:8000/tweets/all
Output:

json
Copy code
[
  {"id":1,"user_id":303,"content":"Distributed systems rock!"},
  {"id":1,"user_id":202,"content":"Sharding made scaling easy!"},
  {"id":1,"user_id":101,"content":"Hello Twitter Simulation!"}
]
🧩 Key Learnings
✨ Concepts Covered:

🧱 Database Sharding (Horizontal Partitioning)

🔑 Partition Key selection (user_id)

🌍 Cross-Shard Data Aggregation

⚙️ Eventual Consistency

🧠 FastAPI Backend Development

🧡 You just simulated a real Twitter-like scaling system using only Python & SQLite!

🧰 Tech Stack
Layer	Tool
Backend API	⚡ FastAPI
Database	🪣 SQLite (Simulated Shards)
ORM	🧩 Native SQLite (no ORM for simplicity)
Language	🐍 Python
Testing	💬 PowerShell curl & Swagger Docs

🌈 Future Improvements
✨ Want to level it up? Try adding:

🗺️ Read replicas (for read scaling)

📊 Dashboard UI (React / HTML)

🧩 Shard rebalance logic

🕵️ Monitoring endpoint (/metrics)

🧸 Author
👩‍💻 Shaik Sumaiah
💌 shaiksumaiahaahil@gmail.com
📍 Full Stack Developer | Passionate about scalable systems 🚀

💖 Thank You!
🎉 Thanks for exploring this mini project!
If you liked it, give it a ⭐ on GitHub — it’ll make my day! 🌞

“Big systems start small — even Twitter began with a single shard.” 🐥

🏷️ Hashtags
#FastAPI #DatabaseSharding #Scalability #BackendDevelopment #PythonProjects #SystemDesign #TwitterClone #FullStackJourney

