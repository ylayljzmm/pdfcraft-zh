#define MyAppName "PdfCraft-zh"
#define MyAppVersion "0.8.0"
#define MyAppPublisher "PdfCraft-zh Community"
#define MyAppURL "https://github.com/ylayljzmm/pdfcraft-zh"
#define MyAppExeName "pdfcraft.exe"

[Setup]
AppId={{8F4A7C21-9E3B-4D5A-8F12-3C6B9A0D1E45}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
DefaultDirName=D:\PdfCraft-zh
DefaultGroupName={#MyAppName}
OutputDir={#SourcePath}\output
OutputBaseFilename=PdfCraft-zh-Setup
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=admin
DisableProgramGroupPage=yes
LicenseFile={#SourcePath}\LICENSE
UninstallDisplayIcon={app}\{#MyAppExeName}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "chinesesimplified"; MessagesFile: "compiler:Languages\ChineseSimplified.isl"

[Files]
Source: "{#SourcePath}\payload\pdfcraft.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\portable.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\README.zh-CN.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\LICENSE"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\COMPLIANCE.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\COMPLIANCE.zh-CN.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#SourcePath}\payload\models\*"; DestDir: "{app}\models"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#SourcePath}\payload\licenses\*"; DestDir: "{app}\licenses"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#SourcePath}\payload\assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#SourcePath}\payload\docs\*"; DestDir: "{app}\docs"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName}"; Flags: nowait postinstall skipifsilent
