import time
import requests

QB_URL = "http://127.0.0.1:2000"
USERNAME = "admin"
PASSWORD = "123456"
SAVE_PATH = "/downloads"  # 需要 qBittorrent 有权限

s = requests.Session()
def login():
    # 登录
    r = s.post(f"{QB_URL}/api/v2/auth/login", data={"username": USERNAME, "password": PASSWORD}, timeout=10)
    if r.text != "Ok.":
        raise RuntimeError(f"Login failed: {r.text}")
def download_video(magnet):
    # 添加任务
    add = s.post(
        f"{QB_URL}/api/v2/torrents/add",
        data={"urls": magnet, "savepath": SAVE_PATH},
        timeout=10
    )
    if add.status_code != 200:
        raise RuntimeError(f"Add failed: {add.status_code} {add.text}")

    print("Added magnet.")

    # 轮询查看任务（按添加时间倒序，取最新一个）
    while True:
        torrents = s.get(f"{QB_URL}/api/v2/torrents/info", params={"sort": "added_on", "reverse": "true"}, timeout=10).json()
        if not torrents:
            print("No torrents found yet...")
            time.sleep(2)
            continue

        t = torrents[0]
        name = t.get("name")
        progress = t.get("progress", 0) * 100
        dlspeed = t.get("dlspeed", 0)
        eta = t.get("eta", -1)

        print(f"{name} | {progress:.2f}% | {dlspeed/1024/1024:.2f} MB/s | ETA={eta}s")
        if progress >= 100:
            print("Done.")
            break

        time.sleep(2)