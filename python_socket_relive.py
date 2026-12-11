import socketio
import time
import re
import requests
# from export_relive import missing_relive_to_file
# from combine_relive_data import create_matched_csv

#missing_relive_to_file()

sio = socketio.Client()

@sio.on("connect")
def on_connect():
    print("Connected to Relive realtime API")

@sio.on("activity_done")
def on_activity_done(data):
    print("Activity ID:", data.get("id"))
    print("Name:", data["activity_info"].get("name"))
    data["activity_page_url"]=link
    print("Page URL:", data.get("activity_page_url"))
    with open("relive_data.txt", "a", encoding="utf-8") as file1:
        file1.write(str(data) + "\n")
        sio.disconnect()




# Read links from file
with open("missing_ids.txt") as f:
    links = [line.strip() for line in f if line.strip()]

for link in links:
    time.sleep(1)
    print(f"Processing: {link}")
    try:

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        }

        r = requests.get(link, headers=headers, timeout=30)
        #r = requests.get(link)
        html = r.text

        # Look for activityId or activity_id
        match = re.search(r'"activityId\\":(\d+)', html)
        if match:
            activiti_id = match.group(1)
            print("Found activityId:", activiti_id)

            # Connect
            sio.connect("https://realtime.api.relive.cc", transports=["websocket"])

            # Subscribe to activity
            sio.emit("listen_activity_done", {"activityId": activiti_id})

            # Keep alive
            sio.wait()

        else:
            print("activityId not found")
    except Exception as e:
        print(f"Error fetching {link}: {e}")

# create_matched_csv()



