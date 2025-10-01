Video_designer/
├── ui/                       # PyQt6 UI
│   ├── main_window.py        # QMainWindow (tabs: AIGC Auto Video Mixer, Caption Ai, etc)
│   ├── tabs/                 # tab contents
│   │   ├── auto_video_mixer.py
│   │   ├── auto_cutter_video.py
│   │   ├── caption_ai.py
│   │   ├── multi_video_joiner.py
|   |   └── clip_bot.py
│   ├── resources/            # icons, qss themes, images
│   └── designer/             # .ui files (if using Qt Designer)
│
├── core/                     # business logic, independent from UI
│   ├── auto_video_mixer.py
│   ├── auto_cutter_video.py
│   ├── caption_ai.py
│   ├── multi_video_joiner.py
|   ├── clip_bot.py
|   └── storage/
│       ├── __init__.py
│       ├── models.py
│       └── query.py
├── tools/
|   ├── faster-whisper-small/
|   └── ffmpeg/
├── fonts/ 
│
├── workers/                  # async tasks
│   └── caption_ai.py         # run caption ai for list video
│
├── utils/                    # helpers
│   ├── logger.py             # logging (write to /logs + GUI log tab)
│   ├── encrypt.py            # simple credential encryption
│   └── paths.py              # handle relative paths (important for exe build)
├── logs/                     # runtime logs
├── app.py
│
├── requirements.txt
└── README.md