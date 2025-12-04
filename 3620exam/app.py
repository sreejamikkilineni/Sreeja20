from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/')
def index():
    return render_template('myform.html')
@app.route('/submit',methods=['POST'])
def submit():
    username=request.form['username']
    password=request.form['password']
    return render_template('greetings.html',username=username,password=password)
if __name__=='__main__':
    app.run(debug=True)