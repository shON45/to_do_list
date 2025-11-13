from flask import Flask , render_template , request
from datetime import datetime
from dotenv import load_dotenv
import os
import pymongo
load_dotenv()
mongo_uri = os.getenv('mongo uri')
client = pymongo.MongoClient(mongo_uri)
db= client.test
app_2=Flask(__name__)
@app_2.route('/')
def home():
    day_of_week= datetime.today().strftime('%A')
    return render_template ('index_2.html', day_of_week=day_of_week)
@app_2.route('/submit',methods=['post'])
def submit():
    form_data = dict(request.form)
    print(form_data)
    return form_data
if __name__=='__main__':
    app_2.run(debug=True)
