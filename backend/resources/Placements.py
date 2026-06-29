from flask_restful import Resource
from models import db, User, Placement as PlacementModel, Role
from flask_jwt_extended import jwt_required, get_jwt_identity 


class Placement(Resource):
    
    
    def get(self):
        return {'message' : 'Welcome to Placement Dashboard!'}, 200
    
    @jwt_required()
    def delete(self, placement_id):
        current_user = get_jwt_identity()
        user = User.query.filter_by(email = current_user).first()
        
        if not user or user.role != Role.admin:
            return {'message' : 'Access Denied. '}, 403
        
        placement = PlacementModel.query.filter_by(placement_id = placement_id).first()
        if not placement:
            return {'message' : 'Invalid Placement'}, 403
        db.session.delete(placement)
        db.session.commit()
        return {'message' : 'Placement Deleted Successfully!'}, 200
    