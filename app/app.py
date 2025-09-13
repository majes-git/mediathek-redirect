from flask import Flask, redirect
import re
import requests
from urllib.parse import urljoin


app = Flask(__name__)

@app.route('/')
def index():
    return 'ERROR: A show name is needed.'


def get_content(url, location):
    """Fetch an HTTP url and extract it's content"""
    content = ''
    full_url = urljoin(url, location)
    r = requests.get(full_url)
    if r.status_code == 200:
        return r.text


@app.route('/brandenburg-aktuell')
def brandenburg_aktuell():
    url = 'https://www.rbb-online.de/'
    entry_location = 'brandenburgaktuell/'
    prefix = 'https://rbbmediapmdp-a.akamaihd.net/content/'
    suffix = '_hd1080-avc1080.mp4'
    entry_content = get_content(url, entry_location)
    match = re.search(r'href="(/brandenburgaktuell/archiv/\d{8}_\d{4}\.html)"', entry_content)
    if match:
        sub_location = match.group(1)
        sub_content = get_content(url, sub_location)
        match = re.search(r'"contentUrl"\s*:\s*".*/content/(.*)_.*\.m3u8"', sub_content)
        stream_url = prefix + match.group(1) + suffix
        return redirect(stream_url)
    else:
        return 'ERROR: Could not find sub_location'

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8000)
