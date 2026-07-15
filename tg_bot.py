# tg_berkantkzBot_api
#
# telegram bot written in python 
# for publishing post updates
# at t.me/u_berkantkz channel.
#
# work in progress for now.
#

import os, requests

host = "https://berkantkz.github.io"
baseurl = "https://berkantkz.github.io/blog"
feed = f"{baseurl}/feed.json"
print(feed)
spotify = "https://open.spotify.com/track/"

berkantkzBot = os.environ.get('BERKANTKZBOT')

posts = requests.get(feed).json()
post = posts[0]

message = ''
message += f"[{post['name']}]({host}{post['url']})\n\n"
message += f"{post['date']}\n\n"
if post['song'] :
    message += f"[spotify]({spotify}{post['song']})\n\n"
message += f"{post['content']}\n"
if len(message) > 999:
    message = message[:999]
    message += f"...\n\n[devamını okuyayım]({host}{post['url']}"

requestUrl = f"https://api.telegram.org/bot{berkantkzBot}/sendMessage"
payload = {
    "chat_id": "@u_berkantkz",
    "text": f"{message}",
    "parse_mode": "markdown",
    "disable_web_page_preview": True,
    "disable_notification": False,
    "reply_to_message_id": 0
}
headers = {
    "User-Agent": "Telegram Bot SDK",
    "accept": "application/json",
    "content-type": "application/json"
}

response = requests.post(requestUrl, json=payload, headers=headers)
print(response.text)
