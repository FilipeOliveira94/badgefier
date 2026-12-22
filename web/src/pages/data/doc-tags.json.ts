// docs.json cut down to what tag matching needs (ids, platform, section tags): the track page's "carries over" line
// reads this (~18 KB compressed) instead of the whole docs library (~470 KB).
import { docsFull } from '../../lib/data';
export const GET = () => new Response(
  JSON.stringify(docsFull.map(({ id, platform, sections }) => ({ id, platform, sections: sections.map(({ id, tags }) => ({ id, tags })) }))),
  { headers: { 'Content-Type': 'application/json' } });
