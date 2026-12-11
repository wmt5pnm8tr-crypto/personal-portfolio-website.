from flask import Flask, render_template, abort
from pathlib import Path
app = Flask(__name__)
PROJECTS = [
    dict(id='video', title='Superbad Video Essay', kind='Film analysis', description='An exploration of how Superbad represents high school friendships and growing up.', role='Research, film analysis and essay development.', skills='Critical thinking, writing and visual storytelling.', file='video-essay.mp4'),
    dict(id='podcast', title='New Jersey Podcast', kind='Audio storytelling', description='A hot-takes podcast exploring why New Jersey is a great place to live.', role='Topic development and preparation of discussion points.', skills='Public speaking, argumentation and storytelling.', file='podcast.mp3'),
    dict(id='website', title='Personal Portfolio Website', kind='Web design', description='A three-page professional portfolio connecting my interests and experience with my career goals.', role='Portfolio planning, with AI assistance for the initial code and design.', skills='Web development, navigation and digital communication.', file=None)
]
@app.route('/')
@app.route('/about')
def about():
    return render_template('about.html', active='about', has_photo=(Path(app.static_folder)/'profile.jpg').is_file())
@app.route('/resume')
def resume():
    return render_template('resume.html', active='resume')
@app.route('/portfolio')
def portfolio():
    return render_template('portfolio.html', active='portfolio', projects=PROJECTS)
@app.route('/portfolio/<project_id>')
def project(project_id):
    item = next((p for p in PROJECTS if p['id']==project_id), None)
    if item is None: abort(404)
    return render_template('project.html', active='portfolio', project=item, available=bool(item['file'] and (Path(app.static_folder)/item['file']).is_file()))
if __name__ == '__main__':
    app.run()
