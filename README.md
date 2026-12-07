# Train's Schedule 

A Flask web app for looking up an Indian train's schedule and route by train number. Train data is retrieved from the Indian Rail API.

## Requirements

- Python 3.9 or newer
- An API key from the Indian Rail API provider

## Setup

Open PowerShell in the project directory and create a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Set your API key in the same PowerShell window. Replace the placeholder with your own key:

Link To Get API = indianrailapi.com
```powershell
$env:INDIAN_RAIL_API_KEY = "YOUR_API_KEY"
```

Start the app:

```powershell
python run.py
```

Open <http://127.0.0.1:5000> in your browser. The environment variable applies to the current terminal session; set it again in a new terminal before starting the app.

### Other shells

For Command Prompt:

```bat
set INDIAN_RAIL_API_KEY=YOUR_API_KEY
python run.py
```

For macOS or Linux:

```sh
export INDIAN_RAIL_API_KEY="YOUR_API_KEY"
python run.py
```

## API

The app exposes this endpoint:

```text
GET /api/train/<train_number>
```

It returns the train name, number, source, destination, and route as JSON. Invalid train numbers return `400`; missing trains or route data return `404`. A missing API key returns `503`. Upstream API/network errors are reported with an appropriate `5xx` response.

## Configuration

`data/app-config.json` contains the default train number shown in the UI and the upstream request timeout in seconds. The API key is read from the `INDIAN_RAIL_API_KEY` environment variable, not from this file.

## Project structure

```text
.
├── data/
│   └── app-config.json
├── app.py
├── python/
│   ├── __init__.py
│   ├── app.py
│   └── train_service.py
├── static/
│   ├── css/style.css
│   └── js/app.js
├── templates/
│   └── index.html
├── requirements.txt
└── run.py
```

## Keep credentials private

Never commit your API key or add it to source files. Set it through your local environment as shown above, and rotate it with the API provider if it is exposed.


