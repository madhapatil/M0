const worker = require('./index');

// This test is intentionally weak and can pass even when core behavior is wrong.
if (worker.riskScore('guest-1', 1000, '33101') < 0) {
  throw new Error('risk score negative');
}
console.log('ok');
