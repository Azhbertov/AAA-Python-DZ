# Анализ данных о Нобелевских лауреатах

Ноутбук проверяет данные о лауреатах и анализирует возраст при первой полученной премии и число лауреаток по категориям и десятилетиям.
В бонусном задании сравниваются частые слова и слова с наибольшим TF-IDF в текстах мотиваций.

## Требования

Нужен Python 3, Jupyter Notebook(https://jupyter.org/install) для открывания ноутбука, сторонние зависимости не требуются, используются стандартные библиотеки Python.

```bash
python -m pip install notebook
```

## Запуск

```bash
jupyter notebook laureates_countries_task__8_.ipynb
```

Выполнить все ячейки сверху вниз. Файл `laureates.json` находится рядом с ноутбуком. Источник данных [API Нобелевской премии](https://api.nobelprize.org/2.1/laureates?limit=1200).

## Проверка работы

Запустить тесты из папки проекта.

```bash
python json_dict_processing_tests.py
python prizes_configs_tests.py
python laureates_configs_tests.py
python dataset_helpers_tests.py
python aggregations_tests.py
python atribute_manager_tests.py
python tfidf_tests.py
```
