from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# ЭТО ГЛАВНОЕ — СОЗДАЁМ ОБЪЕКТ db
db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'user'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)

class Author(db.Model):
    __tablename__ = 'author'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    middle_name = db.Column(db.String(100))
    country = db.Column(db.String(100))
    affiliation = db.Column(db.String(255))
    email = db.Column(db.String(100))
    orcid = db.Column(db.String(50))

class Journal(db.Model):
    __tablename__ = 'journal'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    publisher = db.Column(db.String(255))
    issn = db.Column(db.String(20), unique=True)
    subject = db.Column(db.String(255))
    frequency = db.Column(db.String(50))

class Issue(db.Model):
    __tablename__ = 'issue'
    id = db.Column(db.Integer, primary_key=True)
    journal_id = db.Column(db.Integer, db.ForeignKey('journal.id'), nullable=False)
    volume = db.Column(db.Integer)
    number = db.Column(db.Integer)
    year = db.Column(db.Integer)
    month = db.Column(db.String(20))
    
    journal = db.relationship('Journal', backref='issues')

class Article(db.Model):
    __tablename__ = 'article'
    id = db.Column(db.Integer, primary_key=True)
    issue_id = db.Column(db.Integer, db.ForeignKey('issue.id'), nullable=False)
    title = db.Column(db.String(500), nullable=False)
    abstract = db.Column(db.Text)
    keywords = db.Column(db.Text)
    language = db.Column(db.String(50))
    publication_date = db.Column(db.String(20))
    full_text_link = db.Column(db.String(500))
    pages = db.Column(db.Integer)
    
    issue = db.relationship('Issue', backref='articles')
    
    # Связи (будут работать после создания ArticleAuthor и ArticleTopic)
    authors = db.relationship('Author', secondary='article_author', backref='articles')
    topics = db.relationship('Topic', secondary='article_topic', backref='articles')

class Topic(db.Model):
    __tablename__ = 'topic'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    description = db.Column(db.Text)

class ArticleAuthor(db.Model):
    __tablename__ = 'article_author'
    article_id = db.Column(db.Integer, db.ForeignKey('article.id'), primary_key=True)
    author_id = db.Column(db.Integer, db.ForeignKey('author.id'), primary_key=True)
    author_order = db.Column(db.Integer)

class ArticleTopic(db.Model):
    __tablename__ = 'article_topic'
    article_id = db.Column(db.Integer, db.ForeignKey('article.id'), primary_key=True)
    topic_id = db.Column(db.Integer, db.ForeignKey('topic.id'), primary_key=True)