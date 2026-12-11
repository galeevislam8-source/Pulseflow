[CmdletBinding()]
param(
    [switch]$SkipSync
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

# --- JDK 21 ---
$jdk = $env:JAVA_HOME
if (-not $jdk -or -not (Test-Path (Join-Path $jdk "bin\javac.exe"))) {
    $jdk = Join-Path $env:LOCALAPPDATA "Programs\pulseflow\jdk-21"
}
if (-not (Test-Path (Join-Path $jdk "bin\javac.exe"))) {
    throw "JDK 21 не найден. Установите Temurin 21 или задайте JAVA_HOME."
}

# --- Android SDK ---
$sdk = $env:ANDROID_HOME
if (-not $sdk) {
    $sdk = Join-Path $env:LOCALAPPDATA "Android\Sdk"
}
if (-not (Test-Path (Join-Path $sdk "platforms\android-37.0"))) {
    throw "Android SDK Platform 37.0 не найден в $sdk."
}

$env:JAVA_HOME = $jdk
$env:ANDROID_HOME = $sdk
$env:ANDROID_SDK_ROOT = $sdk
$env:PATH = "$jdk\bin;$sdk\platform-tools;$sdk\cmdline-tools\latest\bin;$env:PATH"

Write-Host "JAVA_HOME   = $jdk"
Write-Host "ANDROID_HOME= $sdk"

# --- Пароли ключа подписи (не хранятся в репозитории) ---
$storePass = $env:PULSEFLOW_STORE_PASSWORD
$keyPass = $env:PULSEFLOW_KEY_PASSWORD
$keyAlias = "pulseflow"
$keystoreProps = Join-Path $root "android\keystore.properties"
if (Test-Path $keystoreProps) {
    foreach ($line in Get-Content $keystoreProps) {
        if ($line -match '^\s*([^#=]+?)\s*=\s*(.*)$') {
            $name = $Matches[1].Trim()
            $value = $Matches[2].Trim()
            switch ($name) {
                'storePassword' { if (-not $storePass) { $storePass = $value } }
                'keyPassword' { if (-not $keyPass) { $keyPass = $value } }
                'keyAlias' { if ($value) { $keyAlias = $value } }
            }
        }
    }
}
if ($storePass) { $env:PULSEFLOW_STORE_PASSWORD = $storePass }
if ($keyPass) { $env:PULSEFLOW_KEY_PASSWORD = $keyPass }

# --- Синхронизация веб-части ---
if (-not $SkipSync) {
    Write-Host "`nСинхронизация www -> android..."
    & npx cap sync android
    if ($LASTEXITCODE -ne 0) {
        throw "npx cap sync android завершился с ошибкой."
    }
}

# --- Ключ подписи ---
$keystore = Join-Path $root "android\app\release-key.jks"
if (-not $storePass -or -not $keyPass) {
    throw "Не заданы пароли ключа. Создайте android/keystore.properties (шаблон: android/keystore.properties.example) или задайте переменные PULSEFLOW_STORE_PASSWORD и PULSEFLOW_KEY_PASSWORD."
}
if (-not (Test-Path $keystore)) {
    Write-Host "`nКлюч не найден, создаю release-key.jks..."
    Push-Location (Join-Path $root "android\app")
    try {
        & (Join-Path $jdk "bin\keytool.exe") -genkeypair -v `
            -keystore release-key.jks `
            -alias $keyAlias `
            -keyalg RSA `
            -keysize 2048 `
            -validity 10000 `
            -storepass $storePass `
            -keypass $keyPass `
            -dname "CN=PulseFlow, OU=Mobile, O=PulseFlow, L=Moscow, ST=Moscow, C=RU"
        if ($LASTEXITCODE -ne 0) {
            throw "keytool завершился с ошибкой."
        }
    }
    finally {
        Pop-Location
    }
}

# --- Сборка ---
Write-Host "`nСборка release APK..."
Push-Location (Join-Path $root "android")
try {
    & .\gradlew.bat assembleRelease --no-daemon
    if ($LASTEXITCODE -ne 0) {
        throw "gradlew assembleRelease завершился с ошибкой."
    }
}
finally {
    Pop-Location
}

# --- Результат ---
$sourceApk = Join-Path $root "android\app\build\outputs\apk\release\app-release.apk"
if (-not (Test-Path $sourceApk)) {
    throw "APK не найден: $sourceApk"
}

$dist = Join-Path $root "dist"
New-Item -ItemType Directory -Force -Path $dist | Out-Null
$targetApk = Join-Path $dist "PulseFlow-1.0-release.apk"
Copy-Item $sourceApk $targetApk -Force

$hash = (Get-FileHash $targetApk -Algorithm SHA256).Hash
$sizeMb = [math]::Round((Get-Item $targetApk).Length / 1MB, 2)

Write-Host "`nГотово."
Write-Host "APK:    $targetApk"
Write-Host "Размер: $sizeMb MB"
Write-Host "SHA256: $hash"
