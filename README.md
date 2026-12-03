# Jarvis Mark 3

![Python](https://img.shields.io/badge/python-3-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-LBPH%20face%20recognition-green)
![Speech](https://img.shields.io/badge/speech-Google%20STT%20%2B%20IBM%20Watson-orange)

A voice assistant that only listens while it can see a face. A camera thread recognises faces with OpenCV, an assistant thread handles spoken commands, and the two run in parallel. Commands cover music, Wikipedia, jokes, date and time and weather, and anything else is passed to IBM Watson Assistant for conversation.

## How it works

```mermaid
flowchart LR
    CAM["Webcam"] --> FACE["Face thread<br/>Haar cascade + LBPH"]
    FACE -->|"name of detected face"| Q(("queue"))
    Q --> LOOP["Assistant thread"]
    MIC["Microphone"] --> STT["Google speech<br/>recognition"] --> LOOP
    LOOP --> CMD{"command?"}
    CMD -->|"play / youtube"| MEDIA["YouTube audio"]
    CMD -->|"wiki / define"| WIKI["Wikipedia summary"]
    CMD -->|"joke, date, time"| LOCAL["Local functions"]
    CMD -->|weather| WX["OpenWeatherMap"]
    CMD -->|"anything else"| IBM["IBM Watson Assistant"]
    WIKI --> TTS["IBM Watson<br/>text to speech"]
    LOCAL --> TTS
    WX --> TTS
    IBM --> TTS
    TTS --> SPK["Speaker"]
```

- The face thread reports every recognised face on a queue, and the assistant thread takes one item from that queue before each listening cycle, so the assistant only listens while someone is in view.
- A command starts after the wake word (default `friday`).
- Speech is transcribed with the free Google web recogniser, and replies are synthesised with IBM Watson Text to Speech and played through `aplay`.

## Voice commands

Say the wake word, then a command. The keyword is removed and the rest is used as the query.

| Say | Action |
|---|---|
| `play <song>` or `youtube <song>` | Search YouTube and play the audio |
| `wiki <topic>`, `wikipedia <topic>` or `define <topic>` | Read the first paragraph of the Wikipedia article |
| `joke` | Tell a joke |
| `date` or `time` | Read the date or the time |
| `weather` | Current weather for your location |
| `shutdown` | Stop the assistant |
| anything else | Sent to IBM Watson Assistant |

## Setup

```bash
pip install -r requirements.txt
```

Linux with ALSA is assumed, because replies and music are played with `aplay`. A microphone and a webcam are required, and `PyAudio` needs the PortAudio development headers (`portaudio19-dev` on Debian and Ubuntu).

### API keys

Credentials are read from environment variables and are never stored in the code.

| Variable | Used for |
|---|---|
| `IBM_TTS_API_KEY`, `IBM_TTS_URL` | IBM Watson Text to Speech |
| `IBM_ASSISTANT_API_KEY`, `IBM_ASSISTANT_URL`, `IBM_ASSISTANT_ID` | IBM Watson Assistant |
| `OPENWEATHER_API_KEY` | OpenWeatherMap |

### Optional settings

| Variable | Default | Meaning |
|---|---|---|
| `JARVIS_WAKE_WORD` | `friday` | Word that starts a command |
| `JARVIS_IGNORE_NAMES` | none | Comma separated names. When one is heard, the rest of the sentence is ignored, so speech aimed at other people is not run as a command |
| `JARVIS_FACE_NAMES` | none | Comma separated names for face ids 1, 2, 3 and so on |
| `JARVIS_DEFAULT_CITY` | `London` | Weather city if the location cannot be detected |

### Enrol faces

Face recognition uses OpenCV's LBPH recogniser with the Haar cascade that ships with OpenCV.

```bash
python face_setup.py enroll 1     # capture 100 images of person 1, then repeat with 2, 3, ...
python face_setup.py train        # writes trainer.yml
export JARVIS_FACE_NAMES="Alice,Bob"
python jarvis.py
```

Weather uses your public IP address to find your city, falling back to `JARVIS_DEFAULT_CITY`.

## Tests

The command routing and the weather module have unit tests that stub out the microphone, camera and network, so they run with only the standard library and `requests`.

```bash
python -m unittest discover -s tests
```

## Project layout

```
.
├── jarvis.py                   Main loop, starts the face and assistant threads
├── face_setup.py               Enrol faces and train the recogniser
├── jarvis_modules/
│   ├── config.py               Settings from environment variables
│   ├── face.py                 Face capture, training and live recognition
│   ├── voice.py                Speech to text
│   ├── tts.py                  Text to speech
│   ├── ibm_assistant.py        Watson Assistant client
│   ├── web.py                  Wikipedia, jokes, date and time
│   ├── weather.py              OpenWeatherMap lookup
│   ├── media.py                YouTube search and playback
│   └── utils.py                Keyword helpers
├── tests/                      Unit tests for command routing and weather
├── docs/development-notes.md   History of the project
└── requirements.txt
```

## Known issues

- `pafy` and `pytube` break regularly when YouTube changes, so music playback may fail.
- Replies and music are played with `aplay`, so playback works on Linux only.
- Speech recognition needs an internet connection.
- This is an experimental fallback version of the assistant. See [docs/development-notes.md](docs/development-notes.md) for how it got here.

## Security

Use a webcam and microphone only on hardware you trust, keep API keys in environment variables, and do not commit the `dataset` folder or `trainer.yml`, which contain face data.
