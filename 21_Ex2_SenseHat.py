import time
from sense_hat import SenseHat

sense = SenseHat()

while True:
    # 1. 讀取氣溫與相對濕度 (RH)
    temp = sense.get_temperature()
    humidity = sense.get_humidity()
    
    # 2. 計算露點溫度
    dew_point = round(temp - (100 - humidity) / 5.0, 1)
    msg = f"DP:{dew_point}C"
    
    # 3. 判斷是否達到凝結條件（氣溫 <= 露點）
    if temp <= dew_point:
        # 閃爍效果：紅字顯示 -> 清除螢幕
        sense.show_message(msg, text_colour=[255, 0, 0], scroll_speed=0.06)
        sense.clear()
        time.sleep(0.4)
        sense.show_message(msg, text_colour=[255, 0, 0], scroll_speed=0.06)
        sense.clear()
        time.sleep(0.4)
    else:
        # 正常顯示（綠字）
        sense.show_message(msg, text_colour=[0, 255, 0], scroll_speed=0.08)