# Сборка подписанного release APK

Скрипт сам находит JDK 21 и Android SDK, синхронизирует `www/`, проверяет ключ
подписи, собирает APK и копирует его в `dist/`.

## Быстрая сборка

Из корня проекта:

```powershell
powershell -ExecutionPolicy Bypass -File .\build-release.ps1
```

Если веб-часть не менялась и синхронизация не нужна:

```powershell
powershell -ExecutionPolicy Bypass -File .\build-release.ps1 -SkipSync
```

## Требования

- JDK 21 (Temurin).
- Android SDK: Platform `android-37.0`, Build-Tools `37.0.0`, Platform-Tools.
- Node.js 18+ и npm.
- Переменные `JAVA_HOME`, `ANDROID_HOME`, `ANDROID_SDK_ROOT`.
- `android/local.properties` с путём к SDK (файл не коммитится).

## Ключ подписи

Файл: `android/app/release-key.jks` (исключён из Git через `.gitignore`).

Пароли не хранятся в репозитории. Укажите их одним из способов:

1. Создайте `android/keystore.properties` по шаблону
   `android/keystore.properties.example`:

   ```properties
   storePassword=ваш_пароль
   keyAlias=pulseflow
   keyPassword=ваш_пароль
   ```

2. Или задайте переменные окружения `PULSEFLOW_STORE_PASSWORD`
   и `PULSEFLOW_KEY_PASSWORD`.

Параметры ключа: alias `pulseflow`, RSA 2048, срок 10000 дней. Сохраните ключ
и пароль: без них невозможно выпускать обновления приложения.

## Иконки

Иконки генерируются скриптом `scripts/generate_icons.py` (нужен Pillow):

```powershell
pip install pillow
python .\scripts\generate_icons.py
```

Скрипт создаёт:

- `dist/icon-512.png` — иконка 512×512 для RuStore;
- `ic_launcher.png` / `ic_launcher_round.png` во всех `mipmap-*`
  (mdpi 48, hdpi 72, xhdpi 96, xxhdpi 144, xxxhdpi 192);
- `ic_launcher_foreground.png` для adaptive-иконок (Android 8+);
- цвет фона `#09090B` в `res/values/ic_launcher_background.xml`.

Дизайн: белый огонёк с вырезом-пульсом на фоне `#09090b`. После изменения
иконок пересоберите APK.

## Результат

```text
dist\PulseFlow-1.0-release.apk
```

Оригинал Gradle:

```text
android\app\build\outputs\apk\release\app-release.apk
```

Параметры текущей сборки:

- package: `com.pulseflow.tracker`
- versionName: `1.0`
- versionCode: `1`
- minSdk: 26
- targetSdk: 37
- подпись: APK Signature Scheme v2
- SHA-256: `BA9E14DF90C6F7777D93D6D9FE4921B4B5E846C46105F6BEAA3EEB492AF02552`

## Публикация в RuStore

Загрузить `dist\PulseFlow-1.0-release.apk` в консоль RuStore.
При обновлении увеличивать `versionCode`/`versionName` в
`android/app/build.gradle` и подписывать тем же ключом.

## Если сборка падает на «Unable to delete directory»

Проект лежит в папке OneDrive. Клиент синхронизации иногда держит файлы
в `node_modules\@capacitor\...\build` и `android\app\build`, из-за чего
Gradle не может удалить временные каталоги.

Быстрое решение — собрать копию проекта вне OneDrive:

```powershell
$src = "C:\Users\User\OneDrive\Desktop\app1\pulseflow"
$dst = "C:\Users\User\AppData\Local\Temp\opencode\pulseflow-build"
robocopy $src $dst /E /XD build .venv __pycache__ dist .gradle
Push-Location "$dst\android"
.\gradlew.bat assembleRelease --no-daemon
Pop-Location
Copy-Item "$dst\android\app\build\outputs\apk\release\app-release.apk" `
    "$src\dist\PulseFlow-1.0-release.apk" -Force
```

Также можно поставить OneDrive на паузу на время сборки.
