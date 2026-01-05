from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tweet_id = db.Column(db.String(50), unique=True)
    text = db.Column(db.Text)

class PostComment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('post.id'))
    text = db.Column(db.Text)

class PageComment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text)
