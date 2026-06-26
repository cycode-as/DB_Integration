from flask import Flask, render_template, redirect, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///userlogin.db"
db = SQLAlchemy(app)

class Login(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), nullable=False)
    userpass = db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f"{self.sno}-{self.username}-{self.userpass}"

@app.route('/add')
def add():
    user=Login(username="Ananya Sharma", userpass="123")
    db.session.add(user)
    db.session.commit()
    alluser=Login.query.all()
    print(alluser)
    return render_template('login.html')

@app.route('/')
def home():
    return render_template('login.html')

if __name__ == '__main__':
    app.run(debug=True)
