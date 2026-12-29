; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{E56AF502-6374-5076-A264-4B73553BAB66}
AppName=LED Blackjack
AppVersion={#AppVersion}
AppVerName=LED Blackjack {#AppVersion}
DefaultDirName={autopf}\LED Blackjack
DefaultGroupName=LED Blackjack
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDBlackjackSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDBlackjack.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDBlackjack\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Blackjack"; Filename: "{app}\LEDBlackjack.exe"
Name: "{autodesktop}\LED Blackjack"; Filename: "{app}\LEDBlackjack.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDBlackjack.exe"; Description: "&Play LED Blackjack now"; Flags: nowait postinstall skipifsilent
