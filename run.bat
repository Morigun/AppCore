@echo off
chcp 65001 >nul
title AppCore

echo ============================================
echo Запуск AppCore с виртуальным окружением
echo ============================================
echo.

REM Проверяем существование виртуальной среды
if not exist "venv\Scripts\activate.bat" (
    echo Создание виртуального окружения...
    python -m venv venv
    echo Виртуальное окружение создано успешно!
    echo.
)

REM Активируем виртуальную среду
echo Активация виртуального окружения...
call venv\Scripts\activate.bat

REM Запускаем приложение
echo Запуск приложения...
python app_launcher.py

REM Если приложение закрыто, держим окно открытым для просмотра ошибок (если есть)
echo.
pause
