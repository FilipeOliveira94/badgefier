// Track and platform card colours (BR in site/index.html): ground, line, accent, ink, muted. Used by the static
// pages (cardVars in content.ts) and, in the browser, by the share card.
export const BR: Record<string, readonly [string, string, string, string, string]> = {
  hub: ['#171a20', '#2a2f38', '#f2c14e', '#e8eaed', '#9aa4ae'], fabric: ['#0a1817', '#1f3d3a', '#34c6a8', '#e2f3f0', '#8fb5ae'],
  azure: ['#0d1520', '#253750', '#4fa3ff', '#e6eef7', '#93a7bf'], powerbi: ['#16140b', '#3a3420', '#f2c811', '#f5f1e3', '#b0a882'],
  claude: ['#1c1a17', '#3b3631', '#d97757', '#f0ede6', '#b3aa9c'], aws: ['#131a26', '#2d3a50', '#ff9900', '#e9edf3', '#9aa7ba'],
  gcp: ['#121316', '#2d3137', '#8ab4f8', '#e8eaed', '#9aa0a6'], databricks: ['#0e1d22', '#264047', '#ff5a3c', '#eef3f4', '#93a9ae'],
};
