<div align="center">

# 🔥 PulseFlow

**Минималистичный офлайн-трекер привычек в стиле Bento UI**

Отмечайте привычки, держите серию, следите за прогрессом — без аккаунтов,
серверов и подключения к интернету.

[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/ru/docs/Web/HTML)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)](https://tailwindcss.com/)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/ru/docs/Web/JavaScript)
[![Capacitor](https://img.shields.io/badge/Capacitor-119EFF?style=for-the-badge&logo=capacitor&logoColor=white)](https://capacitorjs.com/)
[![Android](https://img.shields.io/badge/Android-3DDC84?style=for-the-badge&logo=android&logoColor=white)](https://www.android.com/)

[![Offline](https://img.shields.io/badge/100%25_offline-localStorage-18181B?style=flat-square&logo=databricks&logoColor=white)](#-данные-и-приватность)
[![Platform](https://img.shields.io/badge/platform-Web_%2B_Android-3F3F46?style=flat-square)](#-сборка-android-apk)
[![Status](https://img.shields.io/badge/status-ready_for_portfolio-A1A1AA?style=flat-square)](#)

</div>

---

## 📱 Скриншоты

<table>
  <tr>
    <td align="center" width="33%">
      <img src="docs/screenshots/screen1.jpg" width="240" alt="Дашборд PulseFlow" />
      <br />
      <sub><b>Дашборд</b><br />серия, чекины и прогресс</sub>
    </td>
    <td align="center" width="33%">
      <img src="docs/screenshots/screen2.jpg" width="240" alt="Диалог добавления привычки" />
      <br />
      <sub><b>Новая привычка</b><br />название, категория и время</sub>
    </td>
    <td align="center" width="33%">
      <img src="docs/screenshots/screen3.jpg" width="240" alt="Достижения и экспорт данных" />
      <br />
      <sub><b>Достижения</b><br />прогресс и экспорт в JSON</sub>
    </td>
  </tr>
</table>

> Скриншоты лежат в [`docs/screenshots/`](docs/screenshots/). Инструкция по их
> добавлению — в [`docs/screenshots/README.md`](docs/screenshots/README.md).

---

## ✨ Возможности

| | Фича | Описание |
| :--: | --- | --- |
| 🍱 | **Bento-интерфейс** | Тёмная тема, компактная сетка из трёх карточек, аккуратная типографика Inter + JetBrains Mono |
| 🔥 | **Серии и огонёк** | Счётчик дней подряд, анимированный огонёк и личный рекорд серии |
| 🗓️ | **Тепловая карта** | Активность по дням за последние недели — видно, где были пропуски |
| 📈 | **Динамика и история** | Процент выполнения, график прогресса и список последних отметок |
| ✅ | **Управление привычками** | Создание, редактирование и удаление привычек, ежедневные чекины |
| 🎯 | **Прогресс цели** | «1 из 3 привычек» — прогресс считается по числу выполненных привычек |
| 🔌 | **100% офлайн** | Все данные в `localStorage`, приложение работает в самолётном режиме |
| 📤 | **Экспорт в JSON** | Резервная копия привычек и истории одним файлом |
| 📱 | **Android-приложение** | Нативная оболочка Capacitor, подписанный release APK |

---

## 🧱 Стек

| Слой | Технологии |
| --- | --- |
| Интерфейс | HTML5, Tailwind CSS 3, Lucide Icons, кастомный CSS |
| Логика | Vanilla JavaScript, LocalStorage API, JSON-экспорт |
| Нативная оболочка | Capacitor 9, Android SDK 37 (minSdk 26) |
| Сборка | npm, Tailwind CLI, Gradle 9, PowerShell-скрипт релиза |
| Иконки | Python + Pillow (`scripts/generate_icons.py`) |

Проект намеренно не использует фреймворки: весь UI — один HTML-файл, а API
эмулируется внутри страницы через `localApi` поверх `localStorage`.

---

## 🏗 Архитектура и структура

```text
pulseflow/
├── www/                          # Веб-приложение (единый источник UI)
│   ├── index.html                # Разметка, стили и вся логика приложения
│   └── assets/
│       ├── tailwind.css          # Собранный Tailwind (npm run css:build)
│       ├── fonts.css             # Подключение локальных шрифтов
│       ├── lucide.min.js         # Иконки Lucide (офлайн)
│       └── fonts/*.woff2         # Inter и JetBrains Mono
│
├── android/                      # Нативная оболочка Capacitor
│   ├── app/
│   │   ├── src/main/
│   │   │   ├── java/com/pulseflow/tracker/MainActivity.java
│   │   │   ├── res/              # Иконки, темы, splash-экраны
│   │   │   ├── assets/public/    # Копия www/ (генерируется cap sync)
│   │   │   └── AndroidManifest.xml
│   │   ├── build.gradle          # Версия, подпись, R8
│   │   └── release-key.jks       # Ключ подписи (не коммитится)
│   ├── keystore.properties.example
│   └── gradlew.bat
│
├── docs/
│   └── screenshots/              # screen1.png, screen2.png, screen3.png
│
├── scripts/
│   └── generate_icons.py         # Генерация launcher-иконок и иконки RuStore
│
├── src/
│   └── tailwind.css              # Исходник Tailwind (@tailwind base/components/utilities)
│
├── build-release.ps1             # Синхронизация www -> Android и сборка APK
├── BUILD_ANDROID.md              # Подробная инструкция по Android-сборке
├── capacitor.config.json         # appId, appName, webDir
├── tailwind.config.js
├── package.json
└── README.md
```

**Как это работает**

1. `www/index.html` — единственный источник интерфейса и бизнес-логики.
2. `npx cap sync android` копирует `www/` в `android/app/src/main/assets/public/`.
3. Gradle собирает нативный APK, который открывает локальную копию приложения
   в WebView.
4. Данные живут в `localStorage` устройства и не покидают его.

---

## 🚀 Локальный запуск

### Вариант 1 — просто открыть файл

Откройте `www/index.html` в современном браузере. Приложение полностью
автономно: стили, шрифты, иконки и данные находятся локально.

### Вариант 2 — локальный сервер (рекомендуется)

```bash
npm install
npx serve www
```

Затем откройте адрес из вывода `serve` (обычно `http://localhost:3000`).

### Пересборка стилей

После изменения разметки или классов Tailwind:

```bash
npm run css:build
```

---

## 📦 Сборка Android APK

### Требования

- JDK 21 (Temurin);
- Android SDK: Platform `android-37.0`, Build-Tools `37.0.0`, Platform-Tools;
- Node.js 18+;
- переменные `JAVA_HOME`, `ANDROID_HOME`, `ANDROID_SDK_ROOT`.

### 1. Подготовка ключа подписи

Создайте `android/keystore.properties` по шаблону
`android/keystore.properties.example`:

```properties
storePassword=ваш_пароль
keyAlias=pulseflow
keyPassword=ваш_пароль
```

Либо задайте переменные окружения `PULSEFLOW_STORE_PASSWORD` и
`PULSEFLOW_KEY_PASSWORD`. Сам ключ `android/app/release-key.jks` и файл
`keystore.properties` исключены из Git.

### 2. Сборка

Автоматически (синхронизация + Gradle + копирование APK в `dist/`):

```powershell
powershell -ExecutionPolicy Bypass -File .\build-release.ps1
```

Вручную:

```bash
npm install
npm run css:build
npm run cap:sync

cd android
./gradlew assembleRelease        # Windows: gradlew.bat assembleRelease
```

Готовый файл:

```text
android/app/build/outputs/apk/release/app-release.apk
```

Скрипт `build-release.ps1` дополнительно копирует его в
`dist/PulseFlow-1.0-release.apk`. Подробности, включая обход блокировок
OneDrive, — в [`BUILD_ANDROID.md`](BUILD_ANDROID.md).

---

## 🔐 Данные и приватность

- Нет регистрации, аналитики, трекеров и сетевых запросов.
- Все привычки, отметки и профиль хранятся в `localStorage` браузера/WebView.
- Экспорт в JSON — единственный способ вынести данные наружу.
- Сброс данных доступен в профиле приложения.

---

## 🗺️ Идеи для развития

- [ ] Импорт данных из JSON (сейчас реализован только экспорт)
- [ ] Напоминания через локальные уведомления Android
- [ ] Недельные и месячные цели
- [ ] Светлая тема и выбор акцентного цвета
- [ ] Виджет на домашний экран

---

## 📄 Документация

- [`BUILD_ANDROID.md`](BUILD_ANDROID.md) — сборка, подпись и публикация APK.
- [`docs/screenshots/README.md`](docs/screenshots/README.md) — требования к скриншотам.

---

<div align="center">
  <sub>Сделано с 🔥 для портфолио · PulseFlow © 2026</sub>
</div>
