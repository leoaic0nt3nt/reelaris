# Встроенные скиллы

Выбери один основной скилл под задачу. Если пользователь назвал конкретный скилл, начни с него. Названия ниже позволяют читать инструкции прямо из ZIP. Для исходников и лицензий есть [реестр](../vendor/SOURCES.md).

| Задача | С чего начать |
| --- | --- |
| Удалить повторы или длинные паузы, собрать разговорный ролик | `herk/cut-mistakes`, `herk/cut-silences`, `herk/edit-video` |
| Вертикальный ролик для Codex, проверка среды | `codex-edit/chatgpt-short-video-editor`, `codex-edit/chatgpt-video-editing-setup` |
| Монтаж в Claude, интервью, подкаст, выбор фрагментов | `claude-studio/video-studio-core`, затем по задаче `claude-studio/interview-doc`, `claude-studio/podcast-episode` или `claude-studio/clip-miner` |
| Запись экрана и YouTube, нарезка Shorts | `coley/edit-longform`, `coley/edit-shorts`, `video-agent/youtube-editing` |
| Вертикальное видео со спикером, перебивки, влог | `ghost-editor/ghost-editor`, `video-agent/broll`, `vlog/vlog-auto-edit` |
| Структура референса, монтажный ритм | `rea-video/rea-video` для планов и слоёв, `reav/reav` для драматургии. [Русский разбор](REVERSE.md) |
| Разобрать движение по кадрам и воссоздать слои | `hyperframes/reverse-any-video` вместе с `hyperframes/hyperframes`. Уточни доступность Pro перед использованием внешнего маршрута |
| Цвет, ритм, типографика нового ролика по образцу | `hyperframes/style-sampling`, `openmotion/openmotion-video-to-template` |
| Анимация, графика и титры | `hyperframes/hyperframes`, `claude-remotion/remotion-motion-graphics`, `openmotion/openmotion-director` |
| Локальная нарезка, синхронизация, обработка звука | `openmontage/video-edit`, `ffmpeg-skill/ffmpeg-skill` |
| Съёмка с нескольких камер | `ffmpeg-skill/ffmpeg-skill` локально, `chatcut/multicam-sync` при подключённом ChatCut |
| Два языка, дубляж | `claude-studio/dual-subs`, `openmontage/video-translate` |
| Сделать новый скилл по своему процессу монтажа | `creator-openai/skill-creator` для Codex или `creator-anthropic/skill-creator` для Claude. Сохраняй результат отдельно от оригиналов |

## Как открыть оригинал

`STUDIO` — путь к папке Reelaris, где лежит главный SKILL.md. Работай из папки видеопроекта. Выведи список по имени или без фильтра, прочитай выбранный текст. Только если требуются скрипты или другие файлы, распакуй пакет в новую рабочую папку. Все команды ниже локальные.

```sh
python3 "$STUDIO/scripts/originals.py" list reverse
python3 "$STUDIO/scripts/originals.py" read hyperframes/reverse-any-video
python3 "$STUDIO/scripts/originals.py" read hyperframes --path skills/reverse-any-video/references/start.md
python3 "$STUDIO/scripts/originals.py" extract hyperframes ./work/hyperframes
python3 "$STUDIO/scripts/originals.py" verify
```

Команда `extract` сохраняет относительные пути и права выполнения. В этом примере соседние скиллы находятся в `./work/hyperframes/skills/`. Для FFmpeg Skill корень со скриптами совпадает с папкой распаковки. Не распаковывай коллекцию в глобальный каталог навыков. Если Python недоступен, открой ZIP нужного пакета в [папке с оригиналами](../upstream/packs/) и найди путь по [реестру файлов](../upstream/PACKS.json).

Тарифы, лимиты и совместимость внешних сервисов проверяй отдельно при необходимости. При работе с чужими примерами используй собственные материалы проекта. Применяй [условия Reelaris](../SKILL.md#как-выбрать-встроенный-скилл) для сети, публикации и согласований. Два ранее включённых модуля доступны [отдельными папками](CATALOG.md#модули-внутри-архива).
