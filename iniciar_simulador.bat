@echo off
title CONVERSION LAB v1.0 - Simulador de Analitica de Embudo de Conversion Digital
color 0b
echo ===============================================================================
echo     CONVERSION LAB v1.0 - OPTIMIZACION DEL EMBUDO DE CONVERSION DIGITAL
echo     Octavo Semestre de Marketing - Gestion Analitica de Activos Digitales
echo     Empresa: Dulces Andinos Riobamba
echo ===============================================================================
echo.
echo [1] Abrir simulador directamente en el navegador (Modo Interactivo Standalone)
echo [2] Iniciar servidor Python FastAPI y abrir simulador
echo.
set /p opt="Seleccione una opcion [1 o 2, Enter para 1]: "
if "%opt%"=="2" goto start_server
goto open_browser

:open_browser
echo.
echo Iniciando CONVERSION LAB en tu navegador predeterminado...
start "" "%~dp0index.html"
echo [OK] Simulador ejecutado con exito.
goto end

:start_server
echo.
echo Verificando dependencias e iniciando FastAPI en http://127.0.0.1:8000 ...
start "" python -m uvicorn backend.main:app --reload --port 8000
timeout /t 2 >nul
start "" "%~dp0index.html"
echo [OK] Servidor y simulador iniciados.
goto end

:end
echo.
echo Presione cualquier tecla para salir de esta ventana...
pause >nul
