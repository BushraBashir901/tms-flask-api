#API routes
from flask import Blueprint,jsonify,request
from flask_jwt_extended import jwt_required,get_jwt_identity
from app.utils.vaildators import validate_task
from app import db
from app.models.task import Task


tasks_bp=Blueprint('tasks',__name__,url_prefix='/tasks')

#--------------------protected GET route define----------------#

@tasks_bp.route('',methods=['GET'])
@jwt_required() #Ensure that only logged user can access this 
def get_tasks():
    current_userid=int(get_jwt_identity())#getting user id fron jwt token
    
    #Query parameters
    status = request.args.get('status')      # pending, completed
    priority = request.args.get('priority')  # high, low, medium

    # Start query for current user
    query = Task.query.filter_by(user_id=current_userid)

    # Apply filters
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)

    tasks = query.all()
     # Return tasks as JSON
    return jsonify([{
        'id': t.id,
        'title': t.title,
        'description': t.description,
        'status': t.status,
        'priority': t.priority,
        'category_id': t.category_id
    } for t in tasks])

#-----------------protected CREATE operations define---------------#

@tasks_bp.route('', methods=['POST'])
@jwt_required()
def create_tasks():
    current_userid=int(get_jwt_identity())
    data=request.get_json()
    
    error = validate_task(data)#validate input
    if error:
        return jsonify({'message': error}), 400
    
    #Adding new task
    new_task = Task(
    title=data['title'],
    description=data.get('description'),
    status=data.get('status', 'pending'),   # default value if not provided
    priority=data.get('priority', 'medium'),
    user_id=current_userid,                 # do NOT take from request
    category_id=data.get('category_id') ) # assign category to task 

    db.session.add(new_task)
    db.session.commit()
    return jsonify({'message':'successfully new task added','tasks id ':new_task.id}),201

#-------------------protected Single Task GET route define---------------#

@tasks_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def single_task(id):
    current_userid=int(get_jwt_identity())
    task = Task.query.filter_by(id=id, user_id=current_userid).first()  #only specific user 

    if not task:
        return jsonify({'message':'Task not found'}),404
    
    return jsonify(
        {
        'title':task.title,
         'description':task.description,
         'status':task.status,
         'priority':task.priority,
        #  'due_date':task.due_date,
         'category_id':task.category_id,
         'created_at': task.created_at
        }
         )

#--------------------protected Update Task GET route define----------------#

@tasks_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_tasks(id):
    current_userid=int(get_jwt_identity())
    #filter by id 
    task = Task.query.filter_by(id=id, user_id=current_userid).first() #only specific user 

    if not task:
        return jsonify({'message':'Task not found'}),404
    
    data=request.get_json()   
    error = validate_task(data) #validate
    if error:
        return jsonify({'message': error}), 400

    #update  
    task.title= data.get('title', task.title)
    task.description=data.get('description',task.description)
    task.status=data.get('status',task.status)
    task.priority=data.get('priority',task.priority)
    # task.due_date=data.get('due_date',task.due_date) 
    task.category_id = data.get('category_id', task.category_id)

    #Save change
    db.session.commit()
    return jsonify({'message': 'Task updated successfully'}),200

#------------------protected DELETE Task FROM route define----------------#
 
@tasks_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()   
def delete_tasks(id):
    current_userid=int(get_jwt_identity())
    #only specific user 
    task = Task.query.filter_by(id=id, user_id=current_userid).first() 

    if not task:
        return jsonify({'message': 'Task not found'}), 404

    db.session.delete(task)
    db.session.commit()
    return jsonify({'message': 'Task deleted successfully'})
    