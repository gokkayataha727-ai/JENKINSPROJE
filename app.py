from flask import Flask, jsonify
import database
import os

app = Flask(__name__)

# Uygulama başlarken veritabanını ilklendir
if not os.path.exists(database.DB_PATH):
    database.init_db()

@app.route('/menu', methods=['GET'])
def get_menu_endpoint():
    menu_items = database.get_menu()
    return jsonify({
        "status": "success",
        "count": len(menu_items),
        "data": menu_items
    })

@app.route('/', methods=['GET'])
def index():
    return jsonify({"message": "Cafe API'ye Hosgeldiniz. /menu adresinden menuyu gorebilirsiniz."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
