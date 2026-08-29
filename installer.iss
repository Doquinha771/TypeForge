; TypeForge 1.0.4
#define MyAppName "TypeForge"
#define MyAppVersion "1.0.4"
#define MyAppPublisher "Dokas"
#define PortableFile "release\TypeForge-1.0.4-Portable.exe"

[Setup]
AppId={{D4A3B268-E346-43B5-9C1A-9A1F0D80B63E}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={localappdata}\Programs\TypeForge
DefaultGroupName=TypeForge
OutputDir=release
OutputBaseFilename=TypeForge-1.0.4-Setup
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
CloseApplications=yes
RestartApplications=no
UninstallDisplayName=TypeForge {#MyAppVersion}

[Files]
Source: "{#PortableFile}"; DestDir: "{app}"; DestName: "TypeForge.exe"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\TypeForge"; Filename: "{app}\TypeForge.exe"
Name: "{autodesktop}\TypeForge"; Filename: "{app}\TypeForge.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na area de trabalho"; GroupDescription: "Atalhos:"; Flags: unchecked

[Run]
Filename: "{app}\TypeForge.exe"; Description: "Abrir TypeForge"; Flags: nowait postinstall skipifsilent
