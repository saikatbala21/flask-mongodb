from flask import Flask,request,render_template,jsonify
from dotenv import load_dotenv
import os
import pymongo

load_dotenv()
MONGO_URI=os.getenv('MONGO_URI')
client=pymongo.MongoClient(MONGO_URI)
db=client.demo
collection=db['demo_data']
todo=db['todo_item']
app=Flask(__name__)

@app.route('/submit',methods=['POST'])
def submit():
    f_data=request.get_json(silent=True) or request.form.to_dict()
    if not f_data:
        return jsonify({'error': 'No data recived from form'})
    try:
      res=collection.insert_one(f_data)
      return jsonify({'inserted_id':str(res.inserted_id)})
    except Exception as exc:
        return jsonify({'error': f'Database insertion failed: {exc}'})
    
@app.route('/submittodoitem',methods=['POST'])
def submit_todo(): 
  data=request.get_json(silent=True) or request.form.to_dict()
  itemID=data.get('iID')
  itemUUID=data.get('iUUID')
  itemHash=data.get('iHash')
  name=data.get('iname')
  description=data.get('ides')
  
  if not name or not description:
      return jsonify({'error':'Item name and description required'})
  try:
    res=todo.insert_one({
        'iID':iId,
        'iUUID':iUUID,
        'iHash':iHash,
        'iname': iname,
        'ides': ides
      
    })
    return jsonify({
      'message':'Item stored successfully',
      'itemDescription': description
    })
  except Exception as exc:
          return jsonify({'error': f'Database insertion failed: {exc}'})
    

@app.route('/view')
def view():
  try:
      data = list(collection.find({}, {'_id': 0}))
      return jsonify({'data':data})
  except Exception as exc:
     return jsonify({'error': f'Database insertion failed:{exc}'})
@app.route('/api')
def api():
    with open('data.txt') as f:
        item=[line.strip() for line in f if line.strip()]
    return jsonify(item)
    
        

if __name__=='__main__':
    app.run(host='0.0.0.0',port=9000,debug=True)
