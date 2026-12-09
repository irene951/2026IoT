from flask import Flask, request, jsonify
from sense_hat import SenseHat

app = Flask(__name__)
sense = SenseHat()

@app.route('/orientation', methods=['POST'])
def set_orientation():
    # 支援從 JSON Body 或 URL Query / Form 取得角度參數
    data = request.get_json(silent=True) or {}
    angle = data.get('angle') or request.args.get('angle') or request.form.get('angle')
    
    if angle is None:
        return jsonify({"error": "Missing 'angle' parameter"}), 400
    
    try:
        angle = int(angle)
    except ValueError:
        return jsonify({"error": "Angle must be an integer"}), 400
        
    # 檢查參數是否為合法的四個角度之一
    if angle not in [0, 90, 180, 270]:
        return jsonify({"error": "Invalid angle. Must be 0, 90, 180, or 270"}), 400
        
    # 設定 Sense HAT 方向並印出測試訊息
    sense.set_rotation(angle)
    sense.show_message(f"Rot:{angle}", scroll_speed=0.05)
    
    return jsonify({
        "status": "success",
        "orientation": angle,
        "message": f"Display rotated to {angle} degrees"
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
    
    
    
#一個終端機執行這個程式，另一個輸入以下指令
#curl -X POST -H "Content-Type: application/json" -d "{\"angle\": 180}" http://127.0.0.1:5000/orientation