# Stefan Mastrodimos | Personal Portfolio

ENGCMP 0610 – Project 3. A Flask website with About, Resume and Creative Portfolio pages, Bootstrap styling, project filtering and individual project pages. The updated planning wireframe is included as `wireframe.png`.

## Run locally

Install Python 3, open a terminal in this directory, then run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

On Windows, use `.venv\Scripts\activate` instead of the source command. Open http://127.0.0.1:5000 in a browser. Stop the server with Ctrl+C. Bootstrap is loaded from a CDN and needs an internet connection.

## Before submission

- Your supplied photograph is included as `static/profile.jpg`.
- Add your own original project media as `static/video-essay.mp4` and `static/podcast.mp3` (or revise the filenames in app.py). Only upload material you have permission to share.
- Verify all project descriptions, your individual roles, education and experience. Add dates and exact degree information if desired. The draft uses AI-assisted code and text; revise it to reflect your own work and follow the course AI policy.
- The resume print button lets visitors print or save a PDF using their browser.
- Upload the contents of this folder, including the wireframe, to your class GitHub repository. GitHub Pages cannot run Flask; the repository contains runnable source code rather than a deployed site. If the instructor requires a live deployment, use a Python-compatible hosting service.
