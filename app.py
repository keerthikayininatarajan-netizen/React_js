from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# users api
@app.route('/users', methods=['GET'])
def get_users():

    users = [
        {
            "id": 1,
            "name": "Keerthi",
            "email": "keerthi@gmail.com",
            "phone": "9876543210",
            "website": "keerthi.com"
        },
        {
            "id": 2,
            "name": "Rahul",
            "email": "rahul@gmail.com",
            "phone": "9123456780",
            "website": "rahul.com"
        }
    ]

    return jsonify(users)


# application form api
@app.route('/submit-application', methods=['POST'])
def submit_application():

    # get frontend data
    data = request.json

    # print in terminal
    print("\n===== APPLICATION DATA =====")
    print("Name:", data['name'])
    print("Email:", data['email'])
    print("Age:", data['age'])
    print("Gender:", data['gender'])
    print("Phone:", data['phone'])

    return jsonify({
        "message": "Application Submitted Successfully"
    })


if __name__ == '__main__':
    app.run(debug=True)