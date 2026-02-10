#API routes
from flask import Blueprint,jsonify,request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.category import Category
from app.utils.vaildators import validate_category
from app import db
from app.models.task import Task

categories_bp = Blueprint('categories', __name__, url_prefix='/categories')

#----------------------------CREATE Category---------------------------#

@categories_bp.route('/', methods=['POST'])
@jwt_required()
def create_category():
    data = request.get_json()
    error = validate_category(data) #validator call 
    if error:
        return jsonify({'message': error}), 400
    
    if not data or not data.get('name'):
        return jsonify({'message': 'Category name is required'}), 400

    current_userid = int(get_jwt_identity())

    # prevent duplicate category names for the same user
    existing = Category.query.filter_by(name=data['name'], user_id=current_userid).first()
    
    if existing:
        return jsonify({'message': 'Category already exists'}), 400
    
    new_category = Category(
        name=data['name'],
        user_id=current_userid
    )
    db.session.add(new_category)
    db.session.commit()

    return jsonify({'message': 'Category created successfully', 'category_id': new_category.id}), 201

#------------------------GET All Categories (user-specific)-----------------------#

@categories_bp.route('/', methods=['GET'])
@jwt_required()
def get_categories():
    current_userid = int(get_jwt_identity())
    categories = Category.query.filter_by(user_id=current_userid).all()

    return jsonify([{
        'id': c.id,
        'name': c.name,
        'created_at': c.created_at
    } for c in categories])

#-------------------------UPDATE Category--------------------------------#

@categories_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_category(id):
    data = request.get_json()
    error = validate_category(data)  # validate input
    if error:
        return jsonify({'message': error}), 400
    
    current_userid = int(get_jwt_identity())
    category = Category.query.filter_by(id=id, user_id=current_userid).first()
    
    if not category:
        return jsonify({'message': 'Category not found'}), 404

    category.name = data.get('name', category.name)
    db.session.commit()

    return jsonify({'message': 'Category updated successfully'})

#----------------------------DELETE Category------------------------------#

@categories_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_category(id):
    current_userid = int(get_jwt_identity())
    category = Category.query.filter_by(id=id, user_id=current_userid).first()

    if not category:
        return jsonify({'message': 'Category not found'}), 404

    db.session.delete(category)
    db.session.commit()

    return jsonify({'message': 'Category deleted successfully'})

#----------------------------GET All Tasks in a Category-------------------#

@categories_bp.route('/<int:id>/tasks', methods=['GET'])
@jwt_required()
def get_tasks_in_category(id):
    current_userid = int(get_jwt_identity())
    category = Category.query.filter_by(id=id, user_id=current_userid).first()
    if not category:
        return jsonify({'message': 'Category not found'}), 404

    tasks = Task.query.filter_by(category_id=id, user_id=current_userid).all()

    return jsonify([{
        'id': t.id,
        'title': t.title,
        'description': t.description,
        'status': t.status,
        'priority': t.priority,
        'due_date': t.due_date,
        'created_at': t.created_at
    } for t in tasks])
