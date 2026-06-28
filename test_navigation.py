import re
import pytest
from playwright.sync_api import Page, expect

# Константы
BASE_URL = "https://ardi.kg"  

def test_header_navigation_flow(page: Page):
    """
    TC-NAV-01: Проверка работоспособности критической навигации сайта ARDI.
    """
    page.goto(BASE_URL)
    
    # Степ 2: Тестирование раздела "Проекты"
    # Уточняем локатор через 'header', чтобы избежать 'strict mode violation'
    page.locator("header").get_by_role("link", name="Проекты", exact=True).first.click()
    expect(page).to_have_url(re.compile(r"/projects")) 
    expect(page.get_by_role("heading").first).to_be_visible(timeout=5000)

    # Степ 3: Тестирование раздела "Специалисты"
    page.locator("header").get_by_role("link", name="Специалисты", exact=True).first.click()
    expect(page).to_have_url(re.compile(r"/specialists"))

    # Степ 4: Тестирование раздела "Статьи"
    page.locator("header").get_by_role("link", name="Статьи", exact=True).first.click()
    expect(page).to_have_url(re.compile(r"/articles"))


def test_articles_filter_flow(page: Page):
    """
    TC-FILT-01: Проверка интерактивного фильтра контента на главной странице.
    """
    page.goto(BASE_URL)
    
    # Степ 1: Находим таб фильтра "Личности"
    filter_tab = page.get_by_text("Личности", exact=True)
    expect(filter_tab).to_be_visible(timeout=5000)
    filter_tab.click()
    
    # Степ 2: Ждем обновления контента
    page.wait_for_timeout(2000)
    
    # Степ 3: Кликаем по первой карточке специалиста (они идут заголовками h3)
    # Используем get_by_role("link"), чтобы кликнуть по самой карточке, а не просто тексту
    first_card = page.get_by_role("link", name=re.compile(r"spec", re.IGNORECASE)).first
    expect(first_card).to_be_visible()
    first_card.click()
    
    # Финальный ассерт: проверяем, что мы ушли с главной страницы
    expect(page).not_to_have_url(BASE_URL + "/")