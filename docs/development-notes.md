# Development notes

A short log of how the project evolved.

## 2023, fall back to Mark 3

The earlier version was built on the OpenAI API with a saved conversation that was replayed on every request. A data loss wiped that version, including the trained face model, and the project fell back to Mark 3.

The earlier approach also had a hard limit. Only about 400 tokens could be sent per request, including the saved conversation.

Options considered for a replacement conversation engine were a natural language processing library such as spaCy, or building a service on Azure. Mark 3 uses IBM Watson Assistant for the conversation instead.

The Haar cascade and an empty face model file were added back to the repository so face recognition could be re-trained.

## May 2024, adaptive weather

The weather lookup was changed to detect the current city from the device's public IP address instead of using a fixed city.

## Known problems

- `pafy` and `pytube` break regularly because of YouTube changes, so song playback needs a more reliable method.
- The conversation engine could be replaced by a locally trained model hosted on a cloud service.
