from flask import Flask,request,render_template,redirect,url_for,jsonify
import requests

BACKEND_URL='http://127.0.0.1:9000'

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit',methods=['POST'])
def submit():
    f_data=request.form.to_dict()
    if not f_data:
            return 'There are some error Data is not submited'
    try:
      res=requests.post(BACKEND_URL+'/submit',json=f_data)
      return  redirect(url_for('success'))
    except requests.RequestException as exc:
        return render_template('index.html',error=f'Submission faild:{exc}')
@app.route('/success')
def success():
     return render_template('status.html') 
 
@app.route('/todo')   
def todo():
     return render_template('todo.html') 
 
@app.route('/submittodoitem',methods=['POST'])
def submit_todo():
    todo_data={
        'iID':request.form.get('iID'),
        'iUUID':request.form.get('iUUID'),
        'iHash':request.form.get('iHash'),
        'iname':request.form.get('iname'),
        'ides':request.form.get('ides')
    }
    if not all(todo_data.values()):
        return render_template('todo.html', error='Item ID,UUID,Hash,Name and Item Description are required')
    try:
      res = requests.post(BACKEND_URL +'/submittodoitem', json=todo_data)
      return redirect(url_for('success'))
    except requests.RequestException as exc:
            return render_template('todo.html',error=f'Submission faild:{exc}')

@app.route('/get-data')
def get_data():
    try:
     res=requests.get(BACKEND_URL+'/view')
     return jsonify(res.json())
    except requests.RequestException as exc:
        return jsonify({'error',f'Faild to fetch data from backend:{exc}'})
    
    
if __name__=='__main__':
    app.run(host='0.0.0.0',port=8000,debug=True)