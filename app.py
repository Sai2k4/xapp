from flask import Flask, render_template, request, redirect
from models import db, Post, PostComment, PageComment
from x_api import fetch_text_only_tweets

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


# HOME PAGE (same page for viewing + commenting)
@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':

        # PAGE COMMENT (top comment box)
        if 'page_comment' in request.form:
            comment_text = request.form.get('page_comment')
            if comment_text:
                db.session.add(PageComment(text=comment_text))
                db.session.commit()

        # POST COMMENT (comment under tweet)
        if 'post_comment' in request.form:
            comment_text = request.form.get('post_comment')
            post_id = request.form.get('post_id')

            if comment_text and post_id:
                db.session.add(PostComment(post_id=post_id, text=comment_text))
                db.session.commit()

    page = request.args.get('page', 1, type=int)

    posts = Post.query.paginate(page=page, per_page=10, error_out=False)
    page_comments = PageComment.query.all()
    post_comments = PostComment.query.all()

    return render_template(
        'index.html',
        posts=posts,
        page_comments=page_comments,
        post_comments=post_comments
    )


# FETCH TWEETS
@app.route('/fetch')
def fetch():
    try:
        tweets = fetch_text_only_tweets()
        for t in tweets:
            if not Post.query.filter_by(tweet_id=t['id']).first():
                db.session.add(Post(tweet_id=t['id'], text=t['text']))
        db.session.commit()
    except Exception as e:
        print("Error fetching tweets:", e)

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
