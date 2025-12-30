from generator import create_content

# Test content generation only
print("Testing Gemini content generation...")
create_content("How to clean white sneakers", platform="reddit", type="post")
create_content("Best shoe cleaning tips", platform="reddit", type="comment")

print("✅ Content generation test completed!")
