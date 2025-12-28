from generator import create_content
from finder import scan_reddit, scan_quora

# manual test - generate post
create_content("How to clean white sneakers", platform="reddit", type="post")

# run scanners
scan_reddit()
scan_quora()
