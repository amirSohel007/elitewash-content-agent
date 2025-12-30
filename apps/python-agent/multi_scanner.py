#!/usr/bin/env python3
import praw
import requests
import os
from dotenv import load_dotenv
from db import Drafts
from generator import create_content
import time
import random

load_dotenv()

# Keywords to search for across all platforms
KEYWORDS = [
    "shoe cleaning service",
    "best shoe cleaner", 
    "white sneakers cleaning",
    "professional shoe cleaning",
    "shoe cleaning tips",
    "dirty shoes help",
    "sneaker cleaning",
    "shoe restoration"
]

class MultiPlatformScanner:
    def __init__(self):
        # Reddit setup
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID", "placeholder"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET", "placeholder"), 
            user_agent="elitewash-scanner"
        )
        
    def scan_reddit(self):
        """Scan Reddit for relevant posts"""
        print("🔍 Scanning Reddit...")
        
        subreddits = ["sneakers", "malefashionadvice", "femalefashionadvice", 
                     "AskReddit", "LifeProTips", "CleaningTips", "BuyItForLife"]
        
        for keyword in KEYWORDS:
            for sub_name in subreddits:
                try:
                    subreddit = self.reddit.subreddit(sub_name)
                    
                    for post in subreddit.search(keyword, sort="new", time_filter="week", limit=3):
                        if post.num_comments > 100 or post.score < 5:
                            continue
                            
                        # Check if already processed
                        existing = Drafts.find_one({"sourcePostId": post.id})
                        if existing:
                            continue
                            
                        print(f"📝 Found Reddit post: {post.title[:50]}...")
                        
                        # Generate both post and comment drafts
                        self._create_drafts_for_post(
                            platform="reddit",
                            post_id=post.id,
                            post_title=post.title,
                            post_content=post.selftext,
                            post_url=f"https://reddit.com{post.permalink}"
                        )
                        
                        time.sleep(1)  # Rate limiting
                        
                except Exception as e:
                    print(f"Error scanning Reddit {sub_name}: {e}")
                    continue
    
    def scan_quora(self):
        """Scan Quora for relevant questions (web scraping approach)"""
        print("🔍 Scanning Quora...")
        
        # Note: Quora doesn't have a public API, so this would use web scraping
        # For now, we'll simulate finding relevant questions
        
        simulated_quora_posts = [
            {
                "id": f"quora_{random.randint(1000, 9999)}",
                "title": "What's the best way to clean white leather sneakers?",
                "content": "I have expensive white leather sneakers that are getting dirty...",
                "url": "https://quora.com/example-question-1"
            },
            {
                "id": f"quora_{random.randint(1000, 9999)}",
                "title": "How do I remove stains from my canvas shoes?",
                "content": "My canvas shoes have some tough stains that won't come out...",
                "url": "https://quora.com/example-question-2"
            }
        ]
        
        for post in simulated_quora_posts:
            # Check if already processed
            existing = Drafts.find_one({"sourcePostId": post["id"]})
            if existing:
                continue
                
            print(f"📝 Found Quora question: {post['title'][:50]}...")
            
            self._create_drafts_for_post(
                platform="quora",
                post_id=post["id"],
                post_title=post["title"],
                post_content=post["content"],
                post_url=post["url"]
            )
    
    def _create_drafts_for_post(self, platform, post_id, post_title, post_content, post_url):
        """Create both comment and post drafts for a found post"""
        
        # Create comment draft (reply to the specific post)
        comment_prompt = f"Someone asked: '{post_title}' - {post_content[:200]}"
        create_content(
            topic=comment_prompt,
            platform=platform,
            type="comment",
            source_post_id=post_id,
            source_post_title=post_title,
            source_post_url=post_url
        )
        
        # Also create a general post draft inspired by this topic
        post_prompt = f"Create helpful content about: {post_title}"
        create_content(
            topic=post_prompt,
            platform=platform,
            type="post"
        )
    
    def scan_all_platforms(self):
        """Scan all platforms for relevant content"""
        print("🚀 Starting multi-platform scan...")
        
        try:
            self.scan_reddit()
        except Exception as e:
            print(f"Reddit scan error: {e}")
        
        try:
            self.scan_quora()
        except Exception as e:
            print(f"Quora scan error: {e}")
        
        print("✅ Multi-platform scan completed!")

if __name__ == "__main__":
    scanner = MultiPlatformScanner()
    scanner.scan_all_platforms()