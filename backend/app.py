#This is the milestone 1.
from flask import Flask
#from seed_data import seed_database
from models import db
from flask_cors import CORS
from flask_restful import Api
from flask_jwt_extended import JWTManager
from resources.Home import Home
from resources.Login import Login

app=Flask(__name__)


#JWT Config
app.config["JWT_SECRET_KEY"] = "mango"
jwt = JWTManager(app)

#Database config
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///placement_portal.db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] =False
db.init_app(app)

#CORS config

api = Api(app)
CORS(app)


api.add_resource(Home, "/home")
api.add_resource(Login, "/login")

with app.app_context():
    #db.drop_all()
    db.create_all()
    #seed_database()


if __name__ == "__main__":
    
    app.run(debug=True);

