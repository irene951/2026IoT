# 【積木 1】匯入套件：Flask 建伺服器、request 抓參數、jsonify 回傳 JSON
from flask import Flask, request, jsonify
from sense_hat import SenseHat

# 【積木 2】初始化物件
app = Flask(__name__)
sense = SenseHat()

# 【積木 3】定義 GET 路由（讀取感測器用，瀏覽器可直接開）
@app.route('/sensor', methods=['GET'])
def read_sensor():
    temp = round(sense.get_temperature(), 2)
    # 用 jsonify 把字典包成 JSON 回傳，200 代表 HTTP 成功狀態碼
    return jsonify({"temperature": temp}), 200

# 【積木 4】定義 POST 路由（接收指令控制硬體用）
@app.route('/control', methods=['POST'])
def control_hardware():
    # 萬用抓參數寫法：不管對方用 JSON 傳還是接在網址後面都能抓到
    data = request.get_json(silent=True) or {}
    val = data.get('value') or request.args.get('value')
    
    if val is None:
        return jsonify({"error": "Missing parameter"}), 400  # 400 代表參數錯誤
        
    # 在這裡執行硬體動作（例如顯示文字）
    sense.show_message(str(val))
    return jsonify({"status": "ok", "received": val}), 200


#從網址抓取
#     @app.route('/control', methods=['POST'])
#     def control_hardware():
#         # 直接從網址列抓參數（例如 ?r=255&g=0&b=0）
#         r = request.args.get('r')
#         g = request.args.get('g')
#         b = request.args.get('b')
# 
#         if r is None or g is None or b is None:
#         return jsonify({"error": "Missing parameter"}), 400
# 
#         sense.clear(int(r), int(g), int(b))
#         return jsonify({"status": "ok", "rgb": [int(r), int(g), int(b)]}), 200

# Testing commend
#curl -X POST "http://127.0.0.1:5000/control?r=255&g=0&b=0"

#從JSON抓取
#@app.route('/control', methods=['POST'])
#def control_hardware():
#     # 直接解析對方傳來的 JSON 字典
#     data = request.get_json()
#     
#     r = data.get('r')
#     g = data.get('g')
#     b = data.get('b')
#     
#     if r is None or g is None or b is None:
#         return jsonify({"error": "Missing parameter"}), 400
#         
#     sense.clear(int(r), int(g), int(b))
#     return jsonify({"status": "ok", "rgb": [int(r), int(g), int(b)]}), 200

#Testing commend
#curl -X POST -H "Content-Type: application/json" -d "{\"r\": 255, \"g\": 0, \"b\": 0}" http://127.0.0.1:5000/control

# 【積木 5】啟動伺服器（固定寫在檔案最下面）
if __name__ == '__main__':
    # host='0.0.0.0' 才能讓別台電腦連進來；port=5000 是預設埠號
    app.run(host='0.0.0.0', port=5000)