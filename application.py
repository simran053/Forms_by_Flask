from flask import Flask,render_template,request
from flask_wtf import Form
from wtforms import StringField,SubmitField

FAI=Flask(__name__)



class NameForm(Form):
    sname=StringField()
    submit=SubmitField()

@FAI.route('/webforms',methods=['GET','POST'])
def webforms():
    ENFO=NameForm()
    if request.method=='POST':
        NFDO=NameForm(request.form)
        if NFDO.validate():
            return NFDO.data
    return render_template('webforms.html',ENFO=ENFO)


@FAI.route('/htmlforms',methods=['GET','POST'])
def htmlforms():
    if request.method=='POST':
        name=request.form['name']
        return name
    return render_template('htmlforms.html')



if __name__=='__main__':
    FAI.run(debug=True,host='192.168.0.243')
    