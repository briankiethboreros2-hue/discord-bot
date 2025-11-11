from flask import Flask
import threading, requests, time, os

app = Flask(__name__)

@app.route('/')
def home():
    return "I'm alive!"

def ping_self():
    # Construct permanent .repl.co URL
    repl_name = os.getenv('REPL_SLUG', '<repl-name>')
    username = os.getenv('REPL_OWNER', '<username>')
    url = f"https://{repl_name}.{username}.repl.co"
    
    print(f"🔄 Self-pinger starting. Will ping: {url}")
    
    while True:
        try:
            requests.get(url)
            print(f"✅ Self-ping successful to {url}")
        except Exception as e:
            print("Ping failed:", e)
        time.sleep(240)  # every 4 min

def start_keep_alive():
    # launch the self-pinger in background
    threading.Thread(target=ping_self, daemon=True).start()
    # run Flask as the main process (keeps Replit awake)
    app.run(host='0.0.0.0', port=8080)
