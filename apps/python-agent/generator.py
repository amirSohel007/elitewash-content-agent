import openai
from config import OPENAI_KEY
from db import Drafts

openai.api_key = OPENAI_KEY

def create_content(topic, platform="reddit", type="post"):
    prompt = f"""
    Write an engaging {platform} {type} about the topic: "{topic}".
    Tone casual, helpful, storytelling, soft marketing for Elitewash.
    DO NOT over promote. Just subtly reference service.
    Language: English.
    """

    res = openai.ChatCompletion.create(
        model="gpt-4o",
        messages=[{"role":"user","content":prompt}],
        temperature=0.9
    )

    main = res.choices[0].message.content.strip()

    # Generate 2 rewrite variations
    variations=[]
    for i in range(2):
        alt = openai.ChatCompletion.create(
            model="gpt-4o",
            messages=[
                {"role":"user","content":f"Rewrite this differently but same meaning: {main}"}
            ],
            temperature=1.0
        )
        variations.append(alt.choices[0].message.content.strip())

    Drafts.insert_one({
        "platform":platform,
        "type":type,
        "content": main,
        "variations": variations,
        "keywords": [topic],
        "status":"pending"
    })

    print("✔ Draft added for approval.")
