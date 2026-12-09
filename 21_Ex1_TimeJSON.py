import time
import json
import datetime
from zoneinfo import ZoneInfo
from sense_hat import SenseHat

sense = SenseHat()

while True:
    # 1. 指定時區為 Asia/Taipei（台灣時間 UTC+8）
    tw_time = datetime.datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y-%m-%d %H:%M:%S")
    temp = round(sense.get_temperature(), 2)
    
    # 2. 建立符合題目格式的字典
    data = {
        "time": tw_time,
        "city": "Taipei",
        "temperature": temp
    }
    
    # 3. 轉換成 JSON 字串並印出
    json_str = json.dumps(data)
    print(json_str)
    
    time.sleep(1)