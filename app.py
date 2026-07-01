from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Author, Journal, Issue, Article, Topic, ArticleAuthor, ArticleTopic

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret-key-library'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Главная страница
@app.route('/')
def index():
    articles_count = Article.query.count()
    authors_count = Author.query.count()
    journals_count = Journal.query.count()
    return render_template('index.html', 
                         articles_count=articles_count,
                         authors_count=authors_count,
                         journals_count=journals_count)

# Список статей
@app.route('/articles')
def articles():
    articles = Article.query.all()
    return render_template('articles/list.html', articles=articles)

# Просмотр статьи
@app.route('/article/<int:id>')
def view_article(id):
    article = Article.query.get_or_404(id)
    return render_template('articles/view.html', article=article)

# Добавление статьи
@app.route('/article/add', methods=['GET', 'POST'])
def add_article():
    if request.method == 'POST':
        article = Article(
            issue_id=request.form['issue_id'],
            title=request.form['title'],
            abstract=request.form['abstract'],
            keywords=request.form['keywords'],
            language=request.form['language'],
            publication_date=request.form['publication_date'],
            full_text_link=request.form['full_text_link'],
            pages=request.form['pages'] or None
        )
        db.session.add(article)
        db.session.flush()
        
        author_ids = request.form.getlist('author_ids')
        for i, author_id in enumerate(author_ids, 1):
            aa = ArticleAuthor(article_id=article.id, author_id=int(author_id), author_order=i)
            db.session.add(aa)
        
        topic_ids = request.form.getlist('topic_ids')
        for topic_id in topic_ids:
            at = ArticleTopic(article_id=article.id, topic_id=int(topic_id))
            db.session.add(at)
        
        db.session.commit()
        flash('Статья успешно добавлена!', 'success')
        return redirect(url_for('view_article', id=article.id))
    
    issues = Issue.query.all()
    authors = Author.query.all()
    topics = Topic.query.all()
    return render_template('articles/add.html', issues=issues, authors=authors, topics=topics)

# Редактирование статьи
@app.route('/article/edit/<int:id>', methods=['GET', 'POST'])
def edit_article(id):
    article = Article.query.get_or_404(id)
    
    if request.method == 'POST':
        article.title = request.form['title']
        article.abstract = request.form['abstract']
        article.keywords = request.form['keywords']
        article.language = request.form['language']
        article.publication_date = request.form['publication_date']
        article.full_text_link = request.form['full_text_link']
        article.pages = request.form['pages'] or None
        
        ArticleAuthor.query.filter_by(article_id=id).delete()
        author_ids = request.form.getlist('author_ids')
        for i, author_id in enumerate(author_ids, 1):
            aa = ArticleAuthor(article_id=id, author_id=int(author_id), author_order=i)
            db.session.add(aa)
        
        ArticleTopic.query.filter_by(article_id=id).delete()
        topic_ids = request.form.getlist('topic_ids')
        for topic_id in topic_ids:
            at = ArticleTopic(article_id=id, topic_id=int(topic_id))
            db.session.add(at)
        
        db.session.commit()
        flash('Статья обновлена!', 'success')
        return redirect(url_for('view_article', id=id))
    
    issues = Issue.query.all()
    authors = Author.query.all()
    topics = Topic.query.all()
    return render_template('articles/edit.html', article=article, issues=issues, authors=authors, topics=topics)

# Удаление статьи
@app.route('/article/delete/<int:id>')
def delete_article(id):
    article = Article.query.get_or_404(id)
    db.session.delete(article)
    db.session.commit()
    flash('Статья удалена!', 'success')
    return redirect(url_for('articles'))

# Поиск статей
@app.route('/search', methods=['GET'])
def search():
    keyword = request.args.get('keyword', '')
    
    query = Article.query
    if keyword:
        query = query.filter(
            db.or_(
                Article.title.ilike(f'%{keyword}%'),
                Article.abstract.ilike(f'%{keyword}%'),
                Article.keywords.ilike(f'%{keyword}%')
            )
        )
    
    results = query.all()
    authors = Author.query.all()
    journals = Journal.query.all()
    topics = Topic.query.all()
    
    return render_template('search.html', 
                         results=results, 
                         keyword=keyword,
                         authors=authors,
                         journals=journals,
                         topics=topics)

# Список авторов
@app.route('/authors')
def authors():
    authors = Author.query.all()
    return render_template('authors/list.html', authors=authors)

# Список журналов
@app.route('/journals')
def journals():
    journals = Journal.query.all()
    return render_template('journals/list.html', journals=journals)

# Вход
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user and check_password_hash(user.password_hash, request.form['password']):
            login_user(user)
            return redirect(url_for('index'))
        flash('Неверный логин или пароль', 'danger')
    return render_template('login.html')

# Выход
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)