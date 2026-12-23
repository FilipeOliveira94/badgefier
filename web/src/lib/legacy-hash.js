// Old app addresses (badgefier.com/#dp700-exam-3) and the page each one is now. A classic script, not a module:
// index.astro puts this text in the home page's <head>, so an old link leaves before anything is painted or saved.
// `tracks` maps a track id to how many exams it has (0: no questions yet). Returns null for an address that is not an
// old one (home stays). The rules are the old router's; tests/test_old_urls.py lists every form.
function legacyPath(hash, tracks) {
  var h, m;
  try { h = decodeURIComponent(hash.replace(/^#/, '')); } catch (e) { return null; }
  if (/^(about|docs|lessons|reviews)$/.test(h)) return '/' + h + '/';
  if ((m = h.match(/^lesson-([a-z0-9-]+)$/))) return '/lessons/' + m[1] + '/';
  if ((m = h.match(/^doc-([a-z0-9-]+?)(?:--(.+))?$/))) return '/docs/' + m[1] + '/' + (m[2] ? '#' + encodeURIComponent(m[2]) : '');
  if ((m = h.match(/^exam-(\d)$/))) h = 'dp700-exam-' + m[1]; // the first version of the site had one track
  var id = Object.keys(tracks).filter(function (t) { return h === t || h.indexOf(t + '-') === 0; })[0];
  if (!id) return null;
  var home = '/' + id + '/', rest = h.slice(id.length + 1);
  if (rest === 'docs') return home + 'docs/';
  if (!rest || !tracks[id]) return home;
  if (/^(pack|drill|weak)$/.test(rest)) return home + rest + '/';
  if (/^notes/.test(rest)) return home + 'docs/';
  if (rest === 'lab-windows') return '/lessons/stream-windows/';
  if (rest === 'lab-access') return '/lessons/fabric-access/';
  if ((m = rest.match(/^(exam|review|pack)-(s?)0*([1-9]\d{0,5})$/)) && (m[2] || +m[3] <= tracks[id])) return home + m[1] + '/' + m[2] + m[3] + '/';
  if ((m = rest.match(/^attempt-0*([1-9]\d{0,5})$/))) return home + 'attempt/' + m[1] + '/';
  return home;
}
