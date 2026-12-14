from app import HomePage, ArticlesPage, ArticleEditPage, ReadArticle
from nicegui import ui


@ui.page("/")
def home_page():
    HomePage().out()


@ui.page("/articles")
def articles_page():
    ArticlesPage().out()


@ui.page("/write")
def article_edit():
    ArticleEditPage().out()


@ui.page("/article/{article_id}")
def article_read():
    request = ui.context.client.request
    id = request.path_params.get("article_id")
    if id is not None:
        ReadArticle(int(id)).out()


ui.run()
