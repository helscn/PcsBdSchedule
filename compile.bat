@ECHO OFF

uv run pyinstaller --onedir --noconsole --icon icon.ico --clean^
 --hidden-import reportlab ^
 PcsBdSchedule.py

del dist\PcsBdSchedule\_internal\PySide6\opengl32sw.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6Network.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6Pdf.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6Qml.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6QmlModels.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6Quick.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6Svg.dll
del dist\PcsBdSchedule\_internal\PySide6\Qt6OpenGL.dll
rmdir /q /s dist\PcsBdSchedule\_internal\PySide6\translations
xcopy ".venv\Lib\site-packages\reportlab" "dist\PcsBdSchedule\_internal\reportlab" /E /I
xcopy ".venv\Lib\site-packages\reportlab-4.4.4.dist-info" "dist\PcsBdSchedule\_internal\reportlab-4.4.4.dist-info" /E /I

