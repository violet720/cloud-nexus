// Equal-weight round robin; assumes all servers are healthy.
function distribute(requests, servers) {
  if (!Number.isInteger(requests) || requests < 0 || !Number.isInteger(servers) || servers < 1) throw new RangeError('Invalid counts');
  const counts = Array(servers).fill(0);
  for (let i = 0; i < requests; i++) counts[i % servers]++;
  return counts;
}
if (require.main === module) {
  const assert = require('node:assert/strict');
  assert.deepEqual(distribute(10, 3), [4, 3, 3]);
  assert.deepEqual(distribute(0, 2), [0, 0]);
  console.log(distribute(10, 3));
}
module.exports = { distribute };
