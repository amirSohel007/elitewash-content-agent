#!/usr/bin/env python3
import praw
import os
from dotenv import load_dotenv
from db import Drafts
from generator import create_content

load_dotenv()

# Reddit API setup (you'll need to add these to .env)
reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID", "placeholder"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET", "placeholder"), 
    user_agent="elitewash-scanner"
)

# Keywords to search for
KEYWORDS = [
    "shoe cleaning service",
    "best shoe cleaner", 
    "white sneakers cleaning",
    "professional shoe cleaning",
    "shoe cleaning tips",
    "dirty shoes help"
]

def scan_reddit_posts():
    """Scan Reddit for relevant posts and generate comment drafts"""
    print("🔍 Scanning Reddit for relevant posts...")
    
    for keyword in KEYWORDS:
        try:
            # Search across multiple subreddits
            subreddits = ["sneakers", "malefashionadvice", "femalefashionadvice", "AskReddit", "LifeProTips"]
            
            for sub_name in subreddits:
                try:
                    subreddit = reddit.subreddit(sub_name)
                    
                    # Search recent posts
                    for post in subreddit.search(keyword, sort="new", time_filter="week", limit=5):
                        # Skip if post is too old or has too many comments
                        if post.num_comments > 50:
                            continue
                            
                        # Check if we already have a draft for this post
                        existing = Drafts.find_one({"sourcePostId": post.id})
                        if existing:
                            continue
                            
                        print(f"📝 Found relevant post: {post.title[:50]}...")
                        
                        # Generate contextual comment
                        prompt = f"Reddit post: '{post.title}' - {post.selftext[:200]}"
                        
                        # Create comment draft
                        create_content(
                            topic=prompt,
                            platform="reddit", 
                            type="comment",
                            source_post_id=post.id,
                            source_post_title=post.title,
                            source_post_url=f"https://reddit.com{post.permalink}"
                        )
                        
                except Exception as e:
                    print(f"Error scanning {sub_name}: {e}")
                    continue
                    
        except Exception as e:
            print(f"Error with keyword '{keyword}': {e}")
            continue
    
    print("✅ Reddit scan completed!")

if __name__ == "__main__":
    scan_reddit_posts()