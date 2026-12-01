from db import get_connection
from flask import Flask,request,render_template,jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Flask!"

@app.route("/user/<username>",methods=["GET"])
def hello(username):
    return f"Welcome,{username}!"

@app.route("/user",methods=["GET"])
def get_user_info():
    username=request.args.get("username")
    return f"Welcome, {username}!"

@app.route("/form")
def show_form():
    return render_template("form.html")

@app.route("/login",methods=["POST"])
def login():
    username=request.form.get("username")
    if not username:
        return "用户名不能为空！",400
    return f"Welcome, {username}!"

@app.route("/api/user")
def api_user():
    return jsonify({
        "username": "Tom",
        "age": 22,
        "status": "success"
        })

@app.route("/api/user/<username>")
def api_user_detail(username):
    return jsonify({
         "username": username,
         "status": "success"
    })




@app.route('/users', methods=['GET'])
def get_users():

    conn = get_connection()

    try:

        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users")

        result = cursor.fetchall()

        users = []

        for user in result:

            users.append({
            "id": user[0],
            "username": user[1],
            "age": user[2]

            })

        cursor.close()

        return users

    finally:

        conn.close()

@app.route('/users',methods=['POST'])
def create_user():
    data = request.get_json()

    username = data.get('username')
    age = data.get('age')

    conn = get_connection()
    try:
        cursor = conn.cursor()
        sql = "INSERT INTO users (username,age) VALUES(%s,%s)"
        cursor.execute(sql,(username,age))
        new_id = cursor.lastrowid
        conn.commit()
        cursor.close()
        return jsonify({
            "message":"用户添加成功",
            "id":new_id
        }),201
    finally:
        conn.close()


@app.route('/users/<int:user_id>',methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    age = data.get('age')

    conn = get_connection()
    try:
        cursor = conn.cursor()

        sql = "UPDATE users SET age = %s WHERE id = %s"
        cursor.execute(sql,(age,user_id))

        conn.commit()
        cursor.close()

        return jsonify({
            "message":"用户修改成功"
        }),200
    finally:
        conn.close()


@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
        conn = get_connection()

        try:

            cursor = conn.cursor()

            sql = "DELETE FROM users WHERE id = %s"
            cursor.execute(sql, (user_id,))

            conn.commit()

            affected_rows = cursor.rowcount
            cursor.close()

            if affected_rows == 0:

                return jsonify({

                    "message": "用户不存在"
                                                                                                                 }), 404
            return jsonify({

                "message": "用户删除成"                                                                      }), 200
        finally:
            conn.close()

if __name__ == '__main__':

    app.run(host="0.0.0.0",port=5000,debug=False, use_reloader=False)
