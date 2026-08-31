<<<<<<< HEAD
; TypeForge 1.0.4
#define MyAppName "TypeForge"
#define MyAppVersion "1.0.4"
#define MyAppPublisher "Dokas"
#define PortableFile "release\TypeForge-1.0.4-Portable.exe"
=======
; TypeForge 2.0.1
#define MyAppName "TypeForge"
#define MyAppVersion "2.0.1"
#define MyAppPublisher "Dokas"
#define PortableFile "release\TypeForge-2.0.1-Portable.exe"
>>>>>>> fb11a00 (Hotfix 2.0.1)

[Setup]
AppId={{D4A3B268-E346-43B5-9C1A-9A1F0D80B63E}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
<<<<<<< HEAD
=======
AppVerName={#MyAppName} {#MyAppVersion}
>>>>>>> fb11a00 (Hotfix 2.0.1)
AppPublisher={#MyAppPublisher}
DefaultDirName={localappdata}\Programs\TypeForge
DefaultGroupName=TypeForge
OutputDir=release
<<<<<<< HEAD
OutputBaseFilename=TypeForge-1.0.4-Setup
=======
OutputBaseFilename=TypeForge-2.0.1-Setup
>>>>>>> fb11a00 (Hotfix 2.0.1)
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
CloseApplications=yes
RestartApplications=no
UninstallDisplayName=TypeForge {#MyAppVersion}
<<<<<<< HEAD
=======
SetupIconFile=assets\icon.ico
UninstallDisplayIcon={app}\TypeForge.exe
>>>>>>> fb11a00 (Hotfix 2.0.1)

[Files]
Source: "{#PortableFile}"; DestDir: "{app}"; DestName: "TypeForge.exe"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\TypeForge"; Filename: "{app}\TypeForge.exe"
Name: "{autodesktop}\TypeForge"; Filename: "{app}\TypeForge.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na area de trabalho"; GroupDescription: "Atalhos:"; Flags: unchecked

[Run]
Filename: "{app}\TypeForge.exe"; Description: "Abrir TypeForge"; Flags: nowait postinstall skipifsilent
