# Тестирование клиентской части (верстка и совместимость)

## Объект тестирования
Шаблоны Django: `base.html` (навигация, авторизация, новости, цены),
`animals/list.html`, `contacts/list.html`, формы логина/регистрации,
страница билетов, страница кормления.

## 1. Визуальная целостность
- [ ] Блоки навигации, новостей и цен не «наезжают» друг на друга.
- [ ] Изображения (`latest_news.image`, `animal.image`, `employee.photo`)
      не выходят за границы контейнера, текст корректно обтекает картинку.
- [ ] Разделители `<hr>` отображаются на всю ширину контейнера.
- [ ] Длинные названия животных/новостей переносятся, а не ломают сетку.

## 2. Адаптивность
Проверить ширины: **320, 375, 768, 1024, 1440, 1920 px** и масштаб 100/150/200%.
- [ ] Горизонтальный скролл отсутствует.
- [ ] Меню не перекрывает контент на мобильных.
- [ ] Таблицы/списки животных читаемы на узком экране.

## 3. Интерактивные элементы
- [ ] Все ссылки навигации (`/about/`, `/animals/`, `/news/`, `/contacts/`,
      `/reviews/`, `/openings/`, `/feeding/`, `/enclosures/`, `/statistic/`,
      `/tickets/`) кликабельны и ведут на существующие страницы.
- [ ] Кнопка «Выйти» отправляет POST с CSRF-токеном.
- [ ] Поля форм логина/регистрации/создания животного получают фокус по Tab,
      имеют визуальный `:focus`.
- [ ] Ссылки и кнопки реагируют на `:hover`.
- [ ] Переход на главную по логотипу/названию Zoo (если логотип есть —
      добавить `<a href="/">`).
- [ ] Наличие **favicon** (`/static/favicon.ico`, подключён в `<head>`).

> ⚠️ Замечание по текущему `base.html`: favicon и логотип-ссылка
> отсутствуют — добавить перед тестированием.

## 4. Работа с реальными данными
- [ ] Очень длинная строка (name/species/description на 200+ символов).
- [ ] Очень короткая строка (1 символ, пустая строка → default «неизвестно»).
- [ ] Пустой список животных → отображается «Animals not found».
- [ ] Пустой список сотрудников → «Сотрудники не добавлены».
- [ ] 50+ животных в списке — проверить производительность и читаемость.
- [ ] Животное без картинки, без вольера, без смотрителей (`employee.all` пуст).

## 5. Ошибки 404 и консоль
- [ ] DevTools → **Network**: все запросы статики и страниц = 200/302,
      нет 404 (проверить `/static/`, `/media/`).
- [ ] DevTools → **Console**: нет JS-ошибок и предупреждений о mixed content.

## 6. Кроссбраузерность — таблица совместимости

| Проверка                              | Chrome| Firefox| Safari| Mobile (DevTools)|
|---------------------------------------|:-----:|:------:|:-----:|:----------------:|
| Визуальная целостность блоков         |   +   |    +   |   +   |        +         |
| Адаптивность 320–1920 px              |   +   |    +   |   +   |        +         |
| Кликабельность навигации              |   +   |    +   |   +   |        +         |
| Фокус в полях форм                    |   +   |    +   |   +   |        -         |
| Hover-эффекты                         |   +   |    +   |   +   |        -         |
| Favicon                               |   +   |    +   |   +   |        +         |
| Длинные/короткие строки               |   +   |    +   |   +   |        +         |
| Пустые списки                         |   +   |    +   |   +   |        +         |
| Нет 404 в Network                     |   +   |    +   |   +   |        +         |
| Нет ошибок в Console                  |   +   |    +   |   +   |        +         |

**Инструменты:** Chrome DevTools (Device Toolbar), Firefox Responsive
Design Mode, Safari Web Inspector, BrowserStack (при необходимости).

## 2. Тестирование API в Postman

### 2.1. Объект тестирования

Тестируемые эндпоинты:

| Группа | Эндпоинт | Метод | Назначение |
|--------|----------|-------|------------|
| Auth | `/accounts/login/` | POST | Вход |
| Auth | `/accounts/logout/` | POST | Выход |
| Auth | `/accounts/register/` | POST | Регистрация |
| Animals | `/animals/` | GET | Список животных |
| Animals | `/animals/create/` | POST | Создание (admin) |
| Animals | `/animals/<id>/update/` | POST | Изменение (admin) |
| Animals | `/animals/<id>/delete/` | POST | Удаление (admin) |
| Enclosures | `/enclosures/` | GET | Список вольеров (employee/admin) |
| Feeding | `/feeding/` | GET/POST | Кормление (employee/admin) |
| Tickets | `/tickets/` | GET/POST | Билеты (visitor) |
| News | `/news/` | GET | Новости |
| Contacts | `/contacts/` | GET | Сотрудники |

### 2.2. Связывание запросов (CSRF + sessionid)

Порядок выполнения в коллекции:

1. **`GET {{base_url}}/`** — получаем Cookie `csrftoken`.
   Вкладка **Tests**:
   ```javascript
   pm.test("CSRF cookie received", () => {
       pm.expect(pm.cookies.has('csrftoken')).to.be.true;
   });
   pm.collectionVariables.set('csrftoken', pm.cookies.get('csrftoken'));
   ```

2. **`POST {{base_url}}/accounts/login/`**
   - Body: `x-www-form-urlencoded`
   - Поля: `username`, `password`,
     `csrfmiddlewaretoken = {{csrftoken}}`
   - Tests:
   ```javascript
   pm.test("Login redirect 302", () => pm.response.to.have.status(302));
   pm.test("Session cookie set", () => {
       pm.expect(pm.cookies.has('sessionid')).to.be.true;
   });
   pm.collectionVariables.set('sessionid', pm.cookies.get('sessionid'));
   ```

3. Все последующие запросы выполняются в рамках той же сессии —
   `sessionid` и `csrftoken` подставляются автоматически из Cookie Jar.
   Для POST/PUT/DELETE дополнительно передаётся заголовок
   `X-CSRFToken: {{csrftoken}}`.

### 2.3. Состав коллекции `Zoo Django API`

#### Папка Auth
| # | Запрос | Метод | Ожидание |
|---|--------|-------|----------|
| 1 | Get CSRF | GET `/` | 200, cookie `csrftoken` |
| 2 | Login (admin) | POST `/accounts/login/` | 302, cookie `sessionid` |
| 3 | Login (visitor) | POST `/accounts/login/` | 302, cookie `sessionid` |
| 4 | Logout | POST `/accounts/logout/` | 302 |

#### Папка Animals — позитивные
| # | Запрос | Метод | Ожидание |
|---|--------|-------|----------|
| 5 | List | GET `/animals/` | 200, HTML содержит `<h1>Животные</h1>` |
| 6 | Create (admin) | POST `/animals/create/` | 302 → `/animals/` |
| 7 | Update (admin) | POST `/animals/<id>/update/` | 302 |
| 8 | Delete (admin) | POST `/animals/<id>/delete/` | 302 |

Тело Create (form-data):
`name`, `species`, `family`, `age`, `gender`, `country`,
`csrfmiddlewaretoken = {{csrftoken}}`.

Tests для Create:
```javascript
pm.test("Created and redirected", () => {
    pm.response.to.have.status(302);
    pm.expect(pm.response.headers.get('Location')).to.include('/animals/');
});
```

#### Папка Negative
| # | Запрос | Метод | Ожидание |
|---|--------|-------|----------|
| 9 | List без авторизации | GET `/feeding/` | 302 → `/accounts/login/` |
| 10 | Create без CSRF | POST `/animals/create/` (без `csrfmiddlewaretoken`) | 403 |
| 11 | Create с `age=150` | POST `/animals/create/` | 200 + ошибка валидатора `MaxValueValidator` |
| 12 | Несуществующий ID | GET `/animals/99999/update/` | 404 |
| 13 | Несуществующий URL | GET `/api/nonexistent/` | 404 |
| 14 | Чужой тикет (IDOR) | GET `/tickets/<чужой_id>/` | 403/404 |

Tests для негативных:
```javascript
pm.test("Status is 403", () => pm.response.to.have.status(403));
pm.test("No traceback in body", () => {
    pm.expect(pm.response.text()).to.not.include('Traceback');
});
```
## 3. Базовые проверки безопасности

### 3.1. Доступ без авторизации
| URL | Ожидание | Результат |
|-----|----------|-----------|
| `/feeding/` | 403 → `/accounts/login/` | + |
| `/enclosures/` | 403 → `/accounts/login/` | + |
| `/tickets/` | 403 → `/accounts/login/` | + |

![alt text](image-19.png)

### 3.2. IDOR (подмена ID)
Сценарий: `6` открывает `/tickets/7/`.

![alt text](image-17.png)

### 3.3. Утечка информации в ошибках
- `DEBUG = False` в `settings.py`.

![alt text](image-18.png)

## 4. Автоматизация UI-тестов (Playwright)

### 4.1. Стек
- Python 3.10+
- `pytest-playwright`
- Паттерн **Page Object Model** (тонкий слой)

### 4.2. Структура
```
tests/
├── conftest.py
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── animals_page.py
├── test_animals.py      # позитивные сценарии
├── test_security.py     # IDOR через UI
└── screenshots/         # скриншоты упавших тестов
```

### 4.3. Реализованные рекомендации
| Рекомендация | Реализация |
|--------------|-----------|
| Page Object | `pages/` — локаторы и действия в классах |
| Независимые данные | фикстура `unique_name` (uuid) |
| Явные ожидания | `wait_for_url`, `expect(...).to_be_visible()` |
| Скриншот при падении | хук `pytest_runtest_makereport` + `--screenshot=only-on-failure` |
| Семантические локаторы | `get_by_role`, `get_by_label` вместо CSS/XPath |

### 4.4. Пример теста
```python
def test_admin_can_create_animal(page, unique_name):
    LoginPage(page, BASE).login("admin", "adminpass")
    ap = AnimalsPage(page, BASE)
    ap.open(); ap.click_add()
    page.get_by_label("Имя").fill(unique_name)
    page.get_by_role("button", name="Сохранить").click()
    page.wait_for_url("**/animals/")
    assert unique_name in page.locator("h2").all_inner_texts()
```

### 4.6. Результат
- Все тесты проходят в headless-режиме.
- При падении в `screenshots/` сохраняется PNG с именем теста.
- Тесты не зависят друг от друга (каждый создаёт свои данные через `uuid`).