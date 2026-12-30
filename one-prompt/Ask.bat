@echo off
title One Prompt
chcp 65001 >nul
py -3 "%~dp0ask.py" %*
if errorlevel 1 pause
