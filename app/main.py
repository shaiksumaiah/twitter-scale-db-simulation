from fastapi import FastAPI
from app.models.tweet import Tweet
from app.services.tweet_service import create_tweet, get_tweets_by_user, get_all_tweets
from app.utils.consistency import simulate_eventual_consistency

app = FastAPI(title="Twitter-Scale DB Simulation")

@app.post("/tweet")
def add_tweet(tweet: Tweet):
    simulate_eventual_consistency()
    return create_tweet(tweet.user_id, tweet.content)

@app.get("/tweet/{user_id}")
def get_user_tweets(user_id: int):
    return get_tweets_by_user(user_id)

@app.get("/tweets/all")
def get_all():
    return get_all_tweets()

@app.get("/")
def home():
    return {"message": "🚀 Twitter-Scale DB Simulation is running successfully!"}

