#!/bin/bash
# Скрипт для удаления временных файлов LaTeX в поддиректориях test1, test2, ...

# Переходим в папку, где находится сам скрипт (чтобы можно было запускать из любого места)
cd "$(dirname "$0")"

echo "Поиск и удаление файлов..."

# Находим все файлы с указанными расширениями и удаляем их
find . -type f \( \
    -name "*.aux" -o \
    -name "*.bcf" -o \
    -name "*.bbl" -o \
    -name "*.blg" -o \
    -name "*.fdb_latexmk" -o \
    -name "*.fls" -o \
    -name "*.log" -o \
    -name "*.pdf" -o \
    -name "*.synctex.gz" -o \
    -name "*.run.xml" \
\) -delete

echo "Готово."