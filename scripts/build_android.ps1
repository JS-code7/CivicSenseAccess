[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$QtAndroidDir,

    [Parameter(Mandatory = $true)]
    [string]$AndroidSdkDir,

    [Parameter(Mandatory = $true)]
    [string]$AndroidNdkDir,

    [string]$QtHostPath = '',

    [string]$JdkDir = $env:JAVA_HOME,

    [ValidateSet('Debug', 'Release')]
    [string]$BuildType = 'Debug',

    [string]$DefaultApiUrl = '',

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
if (-not [string]::IsNullOrWhiteSpace($DefaultApiUrl)) {
    Write-Host "Default API URL: $DefaultApiUrl" -ForegroundColor DarkGray
}

$QtAndroidDir = Require-Directory $QtAndroidDir 'Qt Android kit'
$AndroidSdkDir = Require-Directory $AndroidSdkDir 'Android SDK'
$AndroidNdkDir = Require-Directory $AndroidNdkDir 'Android NDK'
if ([string]::IsNullOrWhiteSpace($JdkDir)) {
    throw 'JDK was not supplied and JAVA_HOME is not set. Install a JDK compatible with your Qt version and pass -JdkDir.'
}
$JdkDir = Require-Directory $JdkDir 'JDK'

if ([string]::IsNullOrWhiteSpace($QtHostPath)) {
    $SiblingHost = Join-Path (Split-Path $QtAndroidDir -Parent) 'mingw_64'
    if (Test-Path -LiteralPath $SiblingHost -PathType Container) {
        $QtHostPath = $SiblingHost
    }
}

$QtConfig = Join-Path $QtAndroidDir 'lib\cmake\Qt6\Qt6Config.cmake'
$QtToolchain = Join-Path $QtAndroidDir 'lib\cmake\Qt6\qt.toolchain.cmake'
$NdkToolchain = Join-Path $AndroidNdkDir 'build\cmake\android.toolchain.cmake'
$Adb = Join-Path $AndroidSdkDir 'platform-tools\adb.exe'
$Java = Join-Path $JdkDir 'bin\java.exe'
$Javac = Join-Path $JdkDir 'bin\javac.exe'

foreach ($check in @(
    @{ Path = $QtConfig; Label = 'Qt6Config.cmake in the selected Android Qt kit' },
    @{ Path = $QtToolchain; Label = 'Qt Android qt.toolchain.cmake' },
    @{ Path = $NdkToolchain; Label = 'Android NDK CMake toolchain' },
    @{ Path = $Adb; Label = 'Android SDK platform-tools adb.exe' },
    @{ Path = $Java; Label = 'JDK java.exe' },
    @{ Path = $Javac; Label = 'JDK javac.exe' }
)) {
    if (-not (Test-Path -LiteralPath $check.Path -PathType Leaf)) {
        throw "$($check.Label) was not found: $($check.Path)"
    }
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

Push-Location $RepoRoot
try {
    Write-Host "`n[1/2] Configuring CMake for arm64-v8a with Qt toolchain..." -ForegroundColor Yellow
    $cmakeArgs = @(
        '--preset', 'android-arm64',
        "-DCMAKE_PREFIX_PATH=$QtAndroidDir",
        "-DCMAKE_TOOLCHAIN_FILE=$QtToolchain",
        "-DQT_CHAINLOAD_TOOLCHAIN_FILE=$NdkToolchain",
        "-DANDROID_SDK_ROOT=$AndroidSdkDir",
        "-DANDROID_NDK_ROOT=$AndroidNdkDir",
        "-DANDROID_ABI=arm64-v8a",
        "-DANDROID_PLATFORM=android-26",
        "-DCMAKE_BUILD_TYPE=$BuildType"
    )
    if (-not [string]::IsNullOrWhiteSpace($QtHostPath)) {
        $cmakeArgs += "-DQT_HOST_PATH=$QtHostPath"
    }
    if (-not [string]::IsNullOrWhiteSpace($DefaultApiUrl)) {
        $cmakeArgs += "-DCIVICSENSE_DEFAULT_API_URL=$DefaultApiUrl"
    }
    & cmake @cmakeArgs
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
        throw "The CMake build finished but no APK was found under $BuildDir."
    }

    New-Item -ItemType Directory -Path $ArtifactDir -Force | Out-Null
    $OutputApk = Join-Path $ArtifactDir "CivicSenseAccess-$($BuildType.ToLower())-arm64-v8a.apk"
    Copy-Item -LiteralPath $Apks[0].FullName -Destination $OutputApk -Force

    $Hash = (Get-FileHash -LiteralPath $OutputApk -Algorithm SHA256).Hash.ToLower()
    $SizeMB = [math]::Round((Get-Item $OutputApk).Length / 1MB, 2)
    $SumsPath = Join-Path $ArtifactDir 'SHA256SUMS.txt'
    $Timestamp = (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ")
    "$Hash  $(Split-Path $OutputApk -Leaf)  # BuildType=$BuildType Size=${SizeMB}MB Built=$Timestamp" | Set-Content -Path $SumsPath -Encoding UTF8

    Write-Host "`nAPK created: $OutputApk" -ForegroundColor Green
    Write-Host "APK size: $SizeMB MB"
    Write-Host "SHA-256: $Hash"
    Write-Host "Checksums: $SumsPath"

    if ($Install) {
        Write-Host "`nChecking for an authorized Android device..." -ForegroundColor Yellow
        $DeviceList = & $Adb devices
        if ($LASTEXITCODE -ne 0) { throw 'adb devices failed.' }
        $Authorized = @($DeviceList | Where-Object { $_ -match "`tdevice$" })
        if ($Authorized.Count -eq 0) {
            throw "No authorized Android device found. APK is available at $OutputApk"
        }
        & $Adb install -r $OutputApk
        if ($LASTEXITCODE -ne 0) { throw "adb install failed with exit code $LASTEXITCODE." }
        Write-Host 'APK installed successfully on the connected device.' -ForegroundColor Green
    }
}
finally {
    Pop-Location
}
