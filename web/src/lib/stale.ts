/** Older than ~6 months (183 days): at build time on static pages, when viewed on pages drawn in the browser. */
export const isStale = (ym?: string) => {
  if (!ym) return false;
  const [y, m] = ym.split('-');
  return (Date.now() - new Date(+y!, (+m! || 1) - 1, 1).getTime()) / 864e5 > 183;
};
