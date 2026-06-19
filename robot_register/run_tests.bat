@echo off
echo ========================================================
echo        RUNNING ROBOT FRAMEWORK REGISTRATION TESTS
echo ========================================================
echo.
echo Installing requirements...
pip install -r requirements.txt
echo.
echo Running Robot Framework test cases...
robot register_tests.robot
echo.
echo Tests completed. You can open report.html or log.html in this folder to see detailed results.
pause
