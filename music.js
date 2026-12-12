async function identify(value, kind) {
  value = value.trim();
  if (!value) throw Error('Enter a music link or name.');
  if (!/^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(value)) {
    if (kind === 'auto') throw Error('Choose a content type for a name.');
    return {kind, title: value, partial: kind === 'playlist'};
  }
  const match = value.match(/^https:\/\/open\.spotify\.com\/(?:intl-[a-z-]+\/)?(track|artist|album|playlist)\/([A-Za-z0-9]+)\/?(?:[?#].*)?$/);
  if (!match) throw Error('Enter a supported Spotify link.');
  if (kind !== 'auto' && kind !== match[1]) throw Error('Selected type conflicts with the Spotify link.');
  kind = match[1];
  const source = 'https://open.spotify.com/' + kind + '/' + match[2];
  const result = {kind, source, partial: kind === 'playlist'};
  try {
    const response = await fetch('https://open.spotify.com/oembed?url=' + encodeURIComponent(source),
      {signal: AbortSignal.timeout(8000)});
    if (!response.ok) throw Error();
    const data = await response.json();
    if (!data.title) throw Error();
    return {...result, title: data.title, image: data.thumbnail_url};
  } catch {
    return result;
  }
}

function recordingId(value) {
  try {
    const url = new URL(value.trim());
    if (url.protocol !== 'https:') return null;
    let id;
    if (url.hostname === 'youtu.be') id = url.pathname.slice(1);
    else if (['www.youtube.com','youtube.com','music.youtube.com','m.youtube.com'].includes(url.hostname))
      id = url.searchParams.get('v');
    return /^[\w-]{11}$/.test(id || '') ? id : null;
  } catch {
    return null;
  }
}

function find(item) {
  if (item.id || item.detail.childElementCount) return;
  links(item.detail, (item.title + ' ' + item.artist).trim());
  const label = el('label', 'Paste a YouTube recording link', item.detail);
  const input = el('input', '', label);
  input.type = 'url';
  const select = el('button', 'Use recording', item.detail);
  const message = el('p', '', item.detail);
  select.onclick = () => {
    const id = recordingId(input.value);
    if (!id) {
      message.textContent = 'Paste a YouTube watch or youtu.be link.';
      return;
    }
    item.id = id;
    item.b.textContent = 'Play';
    item.detail.replaceChildren();
    link(item.detail, 'Open recording', 'https://www.youtube.com/watch?v=' + id);
  };
}
