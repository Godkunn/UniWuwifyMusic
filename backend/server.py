import os
from flask import Flask, jsonify, request
import requests
from flask_cors import CORS
from functools import lru_cache
import time

app = Flask(__name__)
CORS(app)

DEEZER_API = "https://api.deezer.com/search"

@lru_cache(maxsize=128)
def cached_search(query: str):
    try:
        res = requests.get(DEEZER_API, params={"q": query, "limit": 20}, timeout=5)
        res.raise_for_status()
        return res.json()
    except Exception:
        return {'data': []}

@app.route('/api/search')
def search():
    query = request.args.get('q', '').strip()[:100]
    if not query:
        return jsonify([])
    
    data = cached_search(query)
    
    results = []
    for track in data.get('data', []):
        try:
            if not track.get('preview'):
                continue
                
            results.append({
                "id": track['id'],
                "title": track.get('title_short', track.get('title', 'Unknown')),
                "artist": track['artist']['name'] if track.get('artist') else 'Unknown',
                "preview": track['preview'],
                "cover": track['album']['cover_medium'] if track.get('album') else '',
                "duration": track.get('duration', 30)
            })
        except KeyError:
            continue
    
    return jsonify(results[:15])  # Limit to 15 results

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))