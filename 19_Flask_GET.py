from flask import Flask, jsonify
from sense_hat import SenseHat

app = Flask(__name__)
sense = SenseHat()

# 瀏覽器網址列直接輸入網址屬於 GET 請求，因此 methods=['GET']（不寫預設也是 GET）
@app.route('/accelerometer', methods=['GET'])
def get_accelerometer():
    # 從 Sense HAT 讀取加速度計原始三軸數值 (x, y, z，單位為 G)
    accel = sense.get_accelerometer_raw()
    #temp = sense.get_temperature()
    
    # 四捨五入方便閱讀
    result = {
        "x": round(accel["x"], 4),
        "y": round(accel["y"], 4),
        "z": round(accel["z"], 4),
        "unit": "g"
        #"temperature": temp
    }
    
    # 以 JSON 格式回傳給瀏覽器顯示
    return jsonify(result), 200

if __name__ == '__main__':
    # host='0.0.0.0' 允許同網段其他設備的瀏覽器連線存取
    app.run(host='0.0.0.0', port=5000)
    
#http://127.0.0.1:5000/accelerometer