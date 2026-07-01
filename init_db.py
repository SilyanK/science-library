from app import app, db
from models import User, Author, Journal, Issue, Article, Topic, ArticleAuthor, ArticleTopic
from werkzeug.security import generate_password_hash

with app.app_context():
    # Создаём таблицы
    db.create_all()
    
    # Добавляем пользователя
    if not User.query.first():
        admin = User(
            username='admin',
            email='admin@library.ru',
            password_hash=generate_password_hash('123'),
            full_name='Администратор'
        )
        db.session.add(admin)
    
    # Добавляем авторов
    if not Author.query.first():
        authors = [
            Author(first_name='Иван', last_name='Иванов', country='Россия', affiliation='НИТУ МИСИС'),
            Author(first_name='Пётр', last_name='Петров', country='Россия', affiliation='МГУ'),
            Author(first_name='Елена', last_name='Сидорова', country='Россия', affiliation='СПбГУ'),
            Author(first_name='Алексей', last_name='Смирнов', country='Россия', affiliation='МФТИ'),
            Author(first_name='Мария', last_name='Кузнецова', country='Россия', affiliation='НИТУ МИСИС')
        ]
        for a in authors:
            db.session.add(a)
    
    # Добавляем журналы
    if not Journal.query.first():
        journals = [
            Journal(name='Вестник НИТУ МИСИС', publisher='МИСИС', issn='1234-5678', subject='Металлургия', frequency='Ежеквартальный'),
            Journal(name='Наука и образование', publisher='МГУ', issn='2345-6789', subject='Образование', frequency='Ежемесячный'),
            Journal(name='Информационные технологии', publisher='МФТИ', issn='3456-7890', subject='IT', frequency='Два раза в год')
        ]
        for j in journals:
            db.session.add(j)
        db.session.flush()
        
        issues = [
            Issue(journal_id=1, volume=10, number=1, year=2024, month='Март'),
            Issue(journal_id=1, volume=10, number=2, year=2024, month='Июнь'),
            Issue(journal_id=2, volume=5, number=3, year=2024, month='Сентябрь'),
            Issue(journal_id=3, volume=1, number=1, year=2023, month='Декабрь')
        ]
        for i in issues:
            db.session.add(i)
        db.session.flush()
        
        topics = [
            Topic(name='Металлургия', description='Обработка металлов и сплавов'),
            Topic(name='ИТ', description='Информационные технологии'),
            Topic(name='Образование', description='Педагогика и методика')
        ]
        for t in topics:
            db.session.add(t)
        db.session.flush()
        
        articles = [
            Article(issue_id=1, title='Новые подходы к обработке металлов', abstract='В статье рассматриваются современные методы обработки металлов и сплавов.', keywords='металлургия, обработка', language='Русский', publication_date='2024-01-15', full_text_link='http://example.com/metal.pdf', pages=15),
            Article(issue_id=2, title='Цифровизация образования', abstract='Анализ цифровых инструментов в современном образовательном процессе.', keywords='образование, цифровизация', language='Русский', publication_date='2024-03-20', full_text_link='http://example.com/edu.pdf', pages=12),
            Article(issue_id=3, title='Машинное обучение в анализе данных', abstract='Обзор методов машинного обучения для анализа больших данных.', keywords='ML, анализ данных', language='Русский', publication_date='2024-06-10', full_text_link='http://example.com/ml.pdf', pages=20)
        ]
        for a in articles:
            db.session.add(a)
        db.session.flush()
        
        article_authors = [
            ArticleAuthor(article_id=1, author_id=1, author_order=1),
            ArticleAuthor(article_id=1, author_id=5, author_order=2),
            ArticleAuthor(article_id=2, author_id=2, author_order=1),
            ArticleAuthor(article_id=2, author_id=3, author_order=2),
            ArticleAuthor(article_id=3, author_id=4, author_order=1)
        ]
        for aa in article_authors:
            db.session.add(aa)
        
        article_topics = [
            ArticleTopic(article_id=1, topic_id=1),
            ArticleTopic(article_id=2, topic_id=3),
            ArticleTopic(article_id=3, topic_id=2)
        ]
        for at in article_topics:
            db.session.add(at)
    
    db.session.commit()
    print('База данных создана и заполнена!')