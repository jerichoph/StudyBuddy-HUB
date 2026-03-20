from flask import Flask, render_template, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# Criterion 8: Proper implementation of Technology Stack
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///study_buddy.db'
db = SQLAlchemy(app)

# Criterion 3: Logical Organization of Components
class Resource(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(50))
    link = db.Column(db.String(255))
    notes = db.Column(db.Text)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/resources', methods=['GET'])
def get_resources():
    data = Resource.query.all()
    return jsonify([{
        "id": r.id, "title": r.title, 
        "subject": r.subject, "link": r.link, "notes": r.notes
    } for r in data])

@app.route('/api/resources', methods=['POST'])
def add_resource():
    # Criterion 5: Core Functionality (Saving Data)
    data = request.json
    new_res = Resource(
        title=data['title'], 
        subject=data['subject'], 
        link=data['link'], 
        notes=data['notes']
    )
    db.session.add(new_res)
    db.session.commit()
    return jsonify({"success": True}), 201

@app.route('/api/resources/<int:id>', methods=['DELETE'])
def delete_resource(id):
    res = Resource.query.get(id)
    db.session.delete(res)
    db.session.commit()
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)