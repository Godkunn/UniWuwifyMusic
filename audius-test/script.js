async function search() {
  const query = document.getElementById('searchInput').value;
  const res = await fetch(`https://api.audius.co/v1/tracks/search?query=${encodeURIComponent(query)}&app_name=UniWuwify`);
  const data = await res.json();

  const resultsDiv = document.getElementById('results');
  resultsDiv.innerHTML = '';

  for (const track of data.data) {
    const title = track.title;
    const artist = track.user.name;
    const trackId = track.id;
    const artwork = track.artwork?.['150x150'] || 'https://via.placeholder.com/100?text=🎵';

    // Now fetch the actual stream URL
    const streamRes = await fetch(`https://api.audius.co/v1/tracks/${trackId}/stream?app_name=UniWuwify`);
    const streamUrl = streamRes.url; // This is a redirect to actual MP3 stream

    const div = document.createElement('div');
    div.className = 'song';
    div.innerHTML = `
      <h3>${title} - ${artist}</h3>
      <img src="${artwork}" alt="Cover" />
      <br/>
      <audio controls src="${streamUrl}"></audio>
    `;
    resultsDiv.appendChild(div);
  }
}