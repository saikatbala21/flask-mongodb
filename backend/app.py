from flask import Flask,request,render_template,jsonify
from dotenv import load_dotenv
import os
import pymongo

load_dotenv()
MONGO_URI=os.getenv('MONGO_URI')
client=pymongo.MongoClient(MONGO_URI)
db=client.demo
collection=db['demo_data']
app=Flask(__name__)

@app.route('/submit',methods=['POST'])
def submit():
    f_data=request.get_json(silent=True) or request.form.to_dict()
    if not f_data:
        return jsonify({'error': 'No data recived from form'})
    collection.insert_one(f_data)
    return 'Data Submitted successfully'

@app.route('/view')
def view():
    data = collection.find({}, {'_id': 0})
    data=list(data)
    for item in data:
      print(item)
      
    data={
        'data':data
    }
    return jsonify(data)

if __name__=='__main__':
    app.run(host='0.0.0.0',port=9000,debug=True)
