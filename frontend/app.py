from flask import Flask,request,render_template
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
    requests.post(BACKEND_URL+'/submit',json=f_data)
    return 'Data Submitted successfully'

@app.route('/get-data')
def get_data():
    res=requests.get(BACKEND_URL+'/view')
    data=res.json()
    return data
    
    
if __name__=='__main__':
    app.run(host='0.0.0.0',port=8000,debug=True)