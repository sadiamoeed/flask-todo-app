from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime,timezone

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATION'] = False
db= SQLAlchemy(app)


class Todo(db.Model):
   sno = db.Column(db.Integer,primary_key = True)
   title = db.Column(db.String(200),nullable = False)
   desc= db.Column(db.String(500),nullable = False)
   date_created= db.Column(db.DateTime(timezone=True),default = lambda: datetime.now(timezone.utc))


   def __repr__(self) :
      return f'{self.sno} - {self.title}'

@app.route('/',methods = ["POST","GET"])
def addTodo():
    if request.method == "POST":
       title = request.form["title"]
       desc= request.form['desc']
 
       todo = Todo(title = title, desc= desc)
       db.session.add(todo)
       db.session.commit()
    alltodos = Todo.query.all()
    return render_template('index.html', alltodos = alltodos)
   

@app.route('/update/<int:sno>',methods = ["POST","GET"])
def update(sno):
   if request.method== "POST":
      title = request.form["title"]
      desc= request.form['desc']
      todo = Todo.query.filter_by(sno=sno).first()
      todo.title = title
      todo.desc = desc
      db.session.add(todo)
      db.session.commit()
      return redirect('/')
     
  
   todo = Todo.query.filter_by(sno=sno).first()
   return render_template('update.html',todo=todo)


@app.route('/delete/<int:sno>')
def delete(sno):
   todo = Todo.query.filter_by(sno = sno).first()
   db.session.delete(todo)
   db.session.commit()
   return redirect('/')

@app.route('/filter')
def filter():

    search_query = request.args.get('q')
    is_search = False

    if search_query:
        is_search = True
        alltodos = Todo.query.filter(
            Todo.title.ilike(f"%{search_query}%")
        ).all()
    else:
        alltodos = Todo.query.all()

    return render_template('index.html', alltodos=alltodos,is_search=True,search_query=search_query)    

@app.route('/about')
def about():
   return render_template('about.html')



if __name__ == "__main__":

  app.run(debug = True, port=8000)

