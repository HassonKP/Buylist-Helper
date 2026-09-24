Set objShell = CreateObject("WScript.Shell")
Set objFSO = CreateObject("Scripting.FileSystemObject")

' Get the folder where this script is located
strScriptPath = objFSO.GetParentFolderName(WScript.ScriptFullName)
strProjectRoot = objFSO.GetParentFolderName(strScriptPath)
strPythonScript = objFSO.BuildPath(strProjectRoot, "src\main.py")
strRequirements = objFSO.BuildPath(strProjectRoot, "config\requirements.txt")
strUvPath = objShell.ExpandEnvironmentStrings("%USERPROFILE%") & "\\.local\\bin\\uv.exe"

' Prefer uv-managed runtime because python.exe may be a Windows Store alias
If objFSO.FileExists(strUvPath) Then
	strCommand = """" & strUvPath & """ run --with-requirements """ & _
				 strRequirements & """ python """ & strPythonScript & """"
	objShell.Run strCommand, 0, False
Else
	' Fallback to python command if uv is unavailable
	objShell.Run "python """ & strPythonScript & """", 0, False
End If
