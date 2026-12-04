@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
echo 【开工前工具链提示】这是只读检查，不安装软件，不连接设备。
where py >nul 2>nul
if errorlevel 1 goto direct
py -3 -B -X utf8 skills\bench-toolchain-setup\scripts\doctor.py --choose
if not errorlevel 1 goto finish
:direct
where python >nul 2>nul
if errorlevel 1 goto withoutpython
for %%P in (python.exe) do set "PYPATH=%%~$PATH:P"
if not defined PYPATH goto withoutpython
echo "%PYPATH%" | findstr /I /C:"Microsoft\WindowsApps\python.exe" >nul
if not errorlevel 1 goto withoutpython
"%PYPATH%" -B -X utf8 skills\bench-toolchain-setup\scripts\doctor.py --choose
if not errorlevel 1 goto finish
:withoutpython
echo 尚未找到可用 Python。无需安装也能打开 docs\TOOLCHAIN.md 与 docs\EXTERNAL_SKILLS.md。
:finish
pause
