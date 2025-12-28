import praw
from config import KEYWORDS
from db import Drafts
from generator import create_content

# Reddit API auth
reddit = praw.Reddit(
    client_id="YOUR_REDDIT_CLIENT_ID",
    client_secret="YOUR_REDDIT_SECRET",
    user_agent="elitewash-agent"
)

def scan_reddit():
    for key in KEYWORDS:
        posts = reddit.subreddit("all").search(key, limit=10)
        for p in posts:
            if len(p.selftext) < 300:  # avoid huge posts
                create_content(topic=key, platform="reddit", type="comment")
                print("Found & created draft for:", p.title)


# (Quora has no official API → we'll automate via scraping later)
def scan_quora():
    # placeholder to integrate Selenium/Playwright scrapers
    print("Quora scanning coming in next push...")
