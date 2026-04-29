Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' Get the folder where this script is located
strScriptPath = objFSO.GetParentFolderName(WScript.ScriptFullName)
strPythonScript = objFSO.BuildPath(strScriptPath, "main.py")

' Run Python silently with the main.py script
' The 0 means hide the window, False means don't wait for it to finish
objShell.Run "python """ & strPythonScript & """", 0, False
