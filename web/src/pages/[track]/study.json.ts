// /<track>/study.json: for each question topic, the doc sections (first six) and lessons that share its tags, as the
// explanation box links them. Worked out at build time so a review doesn't download docs.json (2 MB).
import { catalog, ready, type Track } from '../../lib/data';
import { lessonsFor, secsForTags } from '../../lib/content';
import type { StudyLinks } from '../../lib/question.ts';
import { docPath, lessonPath } from '../../lib/routes.ts';

export function getStaticPaths() {
  return catalog.tracks.filter(ready).map((tr) => ({ params: { track: tr.id }, props: { tr } }));
}
export function GET({ props }: { props: { tr: Track } }) {
  const { tr } = props, out: StudyLinks = {};
  for (const topic of Object.keys(tr.topics || {})) {
    const tags = tr.topicTags?.[topic] || [];
    out[topic] = {
      s: secsForTags(tags, tr).slice(0, 6).map(({ d, s }) => [docPath(d.id, s.id), s.title]),
      l: lessonsFor(tags).map((l) => [lessonPath(l.id), l.title]),
    };
  }
  return new Response(JSON.stringify(out), { headers: { 'Content-Type': 'application/json' } });
}
