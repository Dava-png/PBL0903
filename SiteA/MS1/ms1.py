from flask import Flask, jsonify
from peewee import *
from flask_restful import Resource, Api, reqparse 


app = Flask(__name__)
api = Api(app)

db = SqliteDatabase('../DB-A.db')

class BaseModel(Model):
    class Meta:
        database = db

class TBCarsWeb(BaseModel):
    carname = TextField()
    carbrand = TextField() 
    carmodel = TextField()
    carprice = TextField()
    description = TextField()

def create_tables():
    with db:
        db.create_tables([TBCarsWeb])

@app.route('/')
def masukkeindeks():
    return "MS1 Server Ready"

class CAR(Resource):
    def get(self):
        rows = TBCarsWeb.select()    
        datas=[]

        for row in rows:
            datas.append({
            'id':row.id,
            'carname':row.carname,
            'carbrand':row.carbrand,
            'carmodel':row.carmodel,
            'carprice':row.carprice,
            'description':row.description
        })
        return jsonify(datas)

    def post(self):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserData.add_argument('description')

        parserAmbilData = parserData.parse_args()

        fName = parserAmbilData.get('carname')
        fBrand = parserAmbilData.get('carbrand')
        fModel = parserAmbilData.get('carmodel')
        fPrice = parserAmbilData.get('carprice')
        fDescription = parserAmbilData.get('description')

        car_simpan = TBCarsWeb.create(
            carname = fName,
            carbrand = fBrand, 
            carmodel = fModel,
            carprice = fPrice,
            description = fDescription
            )

        rows = TBCarsWeb.select()    
        datas=[]
        for row in rows:
            datas.append({
                'id':row.id,
                'carname':row.carname,
                'carbrand':row.carbrand,
                'carmodel':row.carmodel,
                'carprice':row.carprice,
                'description':row.description
            })
        return jsonify(datas)

class CARbyID(Resource):
    def get(self, id):
        try:
            row = TBCarsWeb.get_by_id(id)
            return {
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice,
                'description': row.description
            }
        except:
            return {'message': 'Data not found'}, 404

    def put(self, id):
        parserData = reqparse.RequestParser()
        parserData.add_argument('carname')
        parserData.add_argument('carbrand')
        parserData.add_argument('carmodel')
        parserData.add_argument('carprice')
        parserData.add_argument('description')
        parserAmbilData = parserData.parse_args()

        try:
            row = TBCarsWeb.get_by_id(id)
            if parserAmbilData.get('carname'):
                row.carname = parserAmbilData.get('carname')
            if parserAmbilData.get('carbrand'):
                row.carbrand = parserAmbilData.get('carbrand')
            if parserAmbilData.get('carmodel'):
                row.carmodel = parserAmbilData.get('carmodel')
            if parserAmbilData.get('carprice'):
                row.carprice = parserAmbilData.get('carprice')
            if parserAmbilData.get('description'):
                row.description = parserAmbilData.get('description')
            row.save()
            return {'message': 'Data updated successfully'}
        except:
            return {'message': 'Data not found'}, 404

    def delete(self, id):
        try:
            row = TBCarsWeb.get_by_id(id)
            row.delete_instance()
            return {'message': 'Data deleted successfully'}
        except:
            return {'message': 'Data not found'}, 404

class CARSearch(Resource):
    def get(self, keyword):
        rows = TBCarsWeb.select().where(
            (TBCarsWeb.carname.contains(keyword)) |
            (TBCarsWeb.carbrand.contains(keyword)) |
            (TBCarsWeb.carmodel.contains(keyword))
        )
        datas = []
        for row in rows:
            datas.append({
                'id': row.id,
                'carname': row.carname,
                'carbrand': row.carbrand,
                'carmodel': row.carmodel,
                'carprice': row.carprice,
                'description': row.description
            })
        return jsonify(datas)

api.add_resource(CAR, '/cars/', endpoint="cars/")
api.add_resource(CARbyID, '/cars/<int:id>')
api.add_resource(CARSearch, '/carsearch/<string:keyword>')


if __name__ == '__main__':
    create_tables()
    app.run(
        host = '0.0.0.0',
        debug = 'True',
        port=5051
        )