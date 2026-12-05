// Conventional Commits: https://www.conventionalcommits.org
// Format: type(scope?): subject   e.g. "feat(offline): start host with SinglePlayerTransport"
export default {
  extends: ['@commitlint/config-conventional'],
  rules: {
    // Agents append attribution trailers; allow long body/footer lines (URLs, logs).
    'body-max-line-length': [0],
    'footer-max-line-length': [0],
  },
};
