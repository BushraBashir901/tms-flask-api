#API routes 
from flask import Blueprint,jsonify,request
from app.models.user import User
from werkzeug.security import generate_password_hash
from flask_jwt_extended import jwt_required,get_jwt_identity
from flask_jwt_extended import create_access_token
from app.utils.vaildators import validate_register, validate_login  # import your helper functions
from app import db


auth_bp=Blueprint('auth',__name__,url_prefix='/auth')

#--------------------User Register--------------------#

@auth_bp.route('/register',methods=['POST'])
def register():
    data=request.get_json()
    error=validate_register(data) #Validate function call
    if error:
        return jsonify({'message': error}), 400
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message':'Email Already Registered'}),400
    
    hashed_password=generate_password_hash(data['password'])
    
    #Adding new user
    new_user=User(
        email=data['email'],
        username=data['username'],
        password_hash=hashed_password )
    
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message':'Successfully register user'}),201


#------------------------User Login------------------------#

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    error = validate_login(data) #validate login call function
    if error:
        return jsonify({'message': error}), 400
    
    user = User.query.filter_by(email=data['email']).first()
    
    if user and user.check_password(data['password']):
        # Treate user_id as string
        access_token = create_access_token(identity=str(user.id))
        return jsonify(access_token=access_token), 200
    
    return jsonify(msg="Bad credentials"), 401


#------------------------profile view-----------------------#

@auth_bp.route('/profile',methods=['GET'])
@jwt_required()
def view_profile():
    current_userid=int(get_jwt_identity())
    user=User.query.get(current_userid)
    if not user:
        return jsonify({'message': 'User not found'}), 404
    
    return jsonify(
        {
            'id':user.id,
            'email':user.email,
            'username':user.username,
            'created_at':user.created_at
        }
    )
    
    
#------------------------update profile--------------------#

@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    current_userid = int(get_jwt_identity())
    user = User.query.get(current_userid)

    if not user:
        return jsonify({'message': 'User not found'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'message': 'No input provided'}), 400

    # Update username
    user.username = data.get('username', user.username)

    # Update email safely
    new_email = data.get('email')
    if new_email and new_email != user.email:
        if User.query.filter_by(email=new_email).first():
            return jsonify({'message': 'Email already in use'}), 400
        user.email = new_email

    db.session.commit()
    
    return jsonify({'message':'Profile updated Successfully'})
