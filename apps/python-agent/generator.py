import google.generativeai as genai
from db import Drafts
from config import GEMINI_KEY

genai.configure(api_key=GEMINI_KEY)

def format_prompt(topic, platform, type):
    return f"""
    Create an engaging {platform} {type} about "{topic}".
    Style:
    - casual, conversational
    - helpful, valuable
    - soft mention of Elitewash (not spammy)
    Write in English only.
    """

def create_content(topic, platform="reddit", type="post", source_post_id=None, source_post_title=None, source_post_url=None):
    prompt = format_prompt(topic, platform, type)

    # main response
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(prompt)
    main_text = response.text

    # rewrite variations (2 alternatives)
    variations = []
    for _ in range(2):
        alt_response = model.generate_content(
            f"Rewrite differently, same meaning: {main_text}"
        )
        variations.append(alt_response.text)

    draft_data = {
        "platform": platform,
        "type": type,
        "content": main_text,
        "variations": variations,
        "keywords": [topic],
        "status": "pending"
    }
    
    # Add source post info for comments
    if source_post_id:
        draft_data["sourcePostId"] = source_post_id
        draft_data["sourcePostTitle"] = source_post_title
        draft_data["sourcePostUrl"] = source_post_url

    Drafts.insert_one(draft_data)

    print("✔ Gemini draft created & saved to DB")
