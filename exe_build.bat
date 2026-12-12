@echo off
echo ============================
echo   EasyGelAlyzer Auto Build
echo ============================
cd /d %~dp0

rem ---- Read version.py from src/ ----
if not exist src\version.py (
    echo Error: src\version.py not found.
    pause
    exit /b 1
)

for /f "tokens=2 delims== " %%a in (src\version.py) do set CURRENT=%%a
set CURRENT=%CURRENT:"=%
rem Trim leading/trailing spaces
for /f "tokens=* delims= " %%a in ("%CURRENT%") do set CURRENT=%%a

echo Version: %CURRENT%

rem ---- Parse version numbers ----
for /f "tokens=1-3 delims=." %%a in ("%CURRENT%") do (
    set MAJOR=%%a
    set MINOR=%%b
    set PATCH=%%c
)

echo Building EasyGelAlyzer v%CURRENT%

rem ---- Find a usable Python interpreter ----
set "PYTHON_CMD="
where python >nul 2>nul
if not errorlevel 1 (
    python --version >nul 2>&1
    if not errorlevel 1 set "PYTHON_CMD=python"
)

if not defined PYTHON_CMD (
    where py >nul 2>nul
    if not errorlevel 1 (
        py -3 --version >nul 2>&1
        if not errorlevel 1 set "PYTHON_CMD=py -3"
    )
)

if not defined PYTHON_CMD (
    echo Error: No usable Python interpreter was found.
    echo Install Python 3 or add Python / the py launcher to PATH.
    pause
    exit /b 1
)
echo Using Python: %PYTHON_CMD%

rem ---- Run git commands if git is available ----
where git >nul 2>nul
if %ERRORLEVEL% equ 0 (
    git add .
    git commit -m "Build v%CURRENT%"
    git rev-parse --verify "refs/tags/v%CURRENT%" >nul 2>nul
    if not errorlevel 1 (
        echo Tag v%CURRENT% already exists. Skipping tag.
    ) else (
        git tag v%CURRENT%
        if errorlevel 1 (
            echo Error: Failed to create tag v%CURRENT%.
            pause
            exit /b 1
        )
    )
) else (
    echo Git not found, skipping git tagging.
)

rem ---- Set up temp paths to avoid non-ASCII characters in workpath ----
set TEMP_BUILD_DIR=%TEMP%\EasyGelAlyzerBuild_%RANDOM%
set WORK_PATH=%TEMP_BUILD_DIR%\build
set DIST_PATH=%TEMP_BUILD_DIR%\dist
set SPEC_PATH=%TEMP_BUILD_DIR%

echo Using temporary build directory: %TEMP_BUILD_DIR%

rem ---- Clean old local builds ----
rmdir /s /q build 2>nul
rmdir /s /q dist 2>nul
if exist EasyGelAlyzer.spec del EasyGelAlyzer.spec

rem ---- Set icon path ----
set ICON_PATH=%~dp0src\assets\icon.ico
set ICON_OPT=
if exist "%ICON_PATH%" (
    set ICON_OPT=--icon="%ICON_PATH%"
)

rem ---- Run PyInstaller ----
rem - Use absolute paths for all source, path, and resource parameters to avoid spec-relative path resolution errors.
rem - Bundles absolute path to assets/ folder. translations.json is no longer needed since it is compiled directly in Python.
%PYTHON_CMD% -m PyInstaller --onefile --windowed --name EasyGelAlyzer %ICON_OPT% --paths "%~dp0src" --add-data "%~dp0src\assets;assets" --hidden-import i18n --hidden-import i18n.translations --hidden-import ui --hidden-import ui.main_window --hidden-import ui.dialogs --hidden-import ui.preset_manager --hidden-import core --hidden-import core.annotation --hidden-import core.calibration --hidden-import core.excel_export --hidden-import core.image_export --hidden-import core.image_manager --hidden-import core.image_proc --hidden-import core.marker_presets --hidden-import core.project_io --hidden-import core.utils --hidden-import matplotlib.backends.backend_svg --hidden-import matplotlib.backends.backend_pdf --workpath "%WORK_PATH%" --distpath "%DIST_PATH%" --specpath "%SPEC_PATH%" "%~dp0src\main.py"

rem ---- Copy the built executable back to local workspace ----
if exist "%DIST_PATH%\EasyGelAlyzer.exe" (
    mkdir "%~dp0dist" 2>nul
    copy /y "%DIST_PATH%\EasyGelAlyzer.exe" "%~dp0dist\EasyGelAlyzer.exe"
)

rem ---- Clean temporary build directory ----
rmdir /s /q "%TEMP_BUILD_DIR%" 2>nul

rem ---- Create shortcut ----
set SC_PATH=%~dp0EasyGelAlyzer.lnk
set EXE_PATH=%~dp0dist\EasyGelAlyzer.exe
set TEMP_VBS=%TEMP%\CreateShortcut_%RANDOM%.vbs

if not exist "%EXE_PATH%" goto :BUILD_FAIL

:CREATE_SHORTCUT
rem Create the VBScript without using complex parentheses inside Batch IF statements to avoid parser issues.
echo Set ws = CreateObject("WScript.Shell") > "%TEMP_VBS%"
echo Set sc = ws.CreateShortcut("%SC_PATH%") >> "%TEMP_VBS%"
echo sc.TargetPath = "%EXE_PATH%" >> "%TEMP_VBS%"
echo sc.WorkingDirectory = "%~dp0dist" >> "%TEMP_VBS%"
if exist "%ICON_PATH%" echo sc.IconLocation = "%ICON_PATH%" >> "%TEMP_VBS%"
echo sc.Save >> "%TEMP_VBS%"

cscript //nologo "%TEMP_VBS%"
del "%TEMP_VBS%" 2>nul
echo Completed successfully.
goto :END

:BUILD_FAIL
echo Error: Build failed, executable not found.

:END
pause
