[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$QtAndroidDir,

    [Parameter(Mandatory = $true)]
    [string]$AndroidSdkDir,

    [Parameter(Mandatory = $true)]
    [string]$AndroidNdkDir,

    [string]$JdkDir = $env:JAVA_HOME,

    [ValidateSet('Debug', 'Release')]
    [string]$BuildType = 'Debug',

    [switch]$Install
)

$ErrorActionPreference = 'Stop'
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$BuildDir = Join-Path $RepoRoot 'build\android-arm64'
$ArtifactDir = Join-Path $RepoRoot 'artifacts\android'

function Require-Directory([string]$Path, [string]$Label) {
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) {
        throw "$Label directory was not found: $Path"
    }
    return (Resolve-Path -LiteralPath $Path).Path
}

Write-Host "CivicSense Access Android APK build" -ForegroundColor Cyan
Write-Host "Repository: $RepoRoot"
Write-Host "Build type: $BuildType"

$QtAndroidDir = Require-Directory $QtAndroidDir 'Qt Android kit'
$AndroidSdkDir = Require-Directory $AndroidSdkDir 'Android SDK'
$AndroidNdkDir = Require-Directory $AndroidNdkDir 'Android NDK'
if ([string]::IsNullOrWhiteSpace($JdkDir)) {
    throw 'JDK was not supplied and JAVA_HOME is not set. Install a JDK compatible with your Qt version and pass -JdkDir.'
}
$JdkDir = Require-Directory $JdkDir 'JDK'

$QtConfig = Join-Path $QtAndroidDir 'lib\cmake\Qt6\Qt6Config.cmake'
$NdkToolchain = Join-Path $AndroidNdkDir 'build\cmake\android.toolchain.cmake'
$Adb = Join-Path $AndroidSdkDir 'platform-tools\adb.exe'
$Java = Join-Path $JdkDir 'bin\java.exe'
$Javac = Join-Path $JdkDir 'bin\javac.exe'

foreach ($check in @(
    @{ Path = $QtConfig; Label = 'Qt6Config.cmake in the selected Android Qt kit' },
    @{ Path = $NdkToolchain; Label = 'Android NDK CMake toolchain' },
    @{ Path = $Adb; Label = 'Android SDK platform-tools adb.exe' },
    @{ Path = $Java; Label = 'JDK java.exe' },
    @{ Path = $Javac; Label = 'JDK javac.exe' }
)) {
    if (-not (Test-Path -LiteralPath $check.Path -PathType Leaf)) {
        throw "$($check.Label) was not found: $($check.Path)"
    }
}

$PlatformsDir = Join-Path $AndroidSdkDir 'platforms'
$BuildToolsDir = Join-Path $AndroidSdkDir 'build-tools'
if (-not (Test-Path $PlatformsDir -PathType Container) -or -not (Get-ChildItem $PlatformsDir -Directory -ErrorAction SilentlyContinue)) {
    throw "No Android SDK platform is installed under: $PlatformsDir. Install the platform version required by your Qt kit."
}
if (-not (Test-Path $BuildToolsDir -PathType Container) -or -not (Get-ChildItem $BuildToolsDir -Directory -ErrorAction SilentlyContinue)) {
    throw "No Android SDK build-tools are installed under: $BuildToolsDir. Install Android SDK Build-Tools using Android Studio."
}

foreach ($tool in @('cmake', 'ninja')) {
    if (-not (Get-Command $tool -ErrorAction SilentlyContinue)) {
        throw "$tool is not available on PATH. Install it and reopen PowerShell."
    }
}

$env:JAVA_HOME = $JdkDir
$env:ANDROID_HOME = $AndroidSdkDir
$env:ANDROID_SDK_ROOT = $AndroidSdkDir
$env:ANDROID_NDK_HOME = $AndroidNdkDir
$env:ANDROID_NDK_ROOT = $AndroidNdkDir

Write-Host "Qt kit: $QtAndroidDir" -ForegroundColor DarkGray
Write-Host "Android SDK: $AndroidSdkDir" -ForegroundColor DarkGray
Write-Host "Android NDK: $AndroidNdkDir" -ForegroundColor DarkGray
Write-Host "JDK: $JdkDir" -ForegroundColor DarkGray

Push-Location $RepoRoot
try {
    Write-Host "`n[1/2] Configuring CMake for arm64-v8a..." -ForegroundColor Yellow
    & cmake --preset android-arm64 `
        "-DCMAKE_PREFIX_PATH=$QtAndroidDir" `
        "-DCMAKE_TOOLCHAIN_FILE=$NdkToolchain" `
        "-DANDROID_SDK_ROOT=$AndroidSdkDir" `
        "-DANDROID_NDK_ROOT=$AndroidNdkDir" `
        "-DCMAKE_BUILD_TYPE=$BuildType"
    if ($LASTEXITCODE -ne 0) {
        throw "CMake configure failed with exit code $LASTEXITCODE. Review the CMake output above."
    }

    Write-Host "`n[2/2] Building the Android target..." -ForegroundColor Yellow
    & cmake --build --preset android-arm64 --config $BuildType --parallel
    if ($LASTEXITCODE -ne 0) {
        throw "Android build failed with exit code $LASTEXITCODE. Review the compiler/Qt output above."
    }

    $Apks = @(Get-ChildItem -Path $BuildDir -Filter '*.apk' -File -Recurse -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending)
    if ($Apks.Count -eq 0) {
        throw "The CMake build finished but no APK was found under $BuildDir. Do not treat this as a successful APK build. Inspect the Qt deployment output and CMake configuration."
    }

    New-Item -ItemType Directory -Path $ArtifactDir -Force | Out-Null
    $OutputApk = Join-Path $ArtifactDir "CivicSenseAccess-$($BuildType.ToLower())-arm64-v8a.apk"
    Copy-Item -LiteralPath $Apks[0].FullName -Destination $OutputApk -Force

    Write-Host "`nAPK created: $OutputApk" -ForegroundColor Green
    Write-Host "APK size: $([math]::Round((Get-Item $OutputApk).Length / 1MB, 2)) MB"

    if ($Install) {
        Write-Host "`nChecking for an authorized Android device..." -ForegroundColor Yellow
        $DeviceList = & $Adb devices
        if ($LASTEXITCODE -ne 0) { throw 'adb devices failed. Check Android SDK platform-tools.' }
        $Authorized = @($DeviceList | Where-Object { $_ -match "`tdevice$" })
        if ($Authorized.Count -eq 0) {
            throw "No authorized Android device found. Enable Developer options and USB debugging, connect the phone, accept its RSA prompt, then rerun with -Install. APK is available at $OutputApk"
        }
        & $Adb install -r $OutputApk
        if ($LASTEXITCODE -ne 0) { throw "adb install failed with exit code $LASTEXITCODE. The APK remains at $OutputApk" }
        Write-Host 'APK installed successfully on the connected device.' -ForegroundColor Green
    }

    Write-Host "`nCopy the APK to your phone and open it to install. Android may ask you to allow installs from that file manager/browser." -ForegroundColor Cyan
}
finally {
    Pop-Location
}
