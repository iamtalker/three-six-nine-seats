// 삼육구 규칙: 3, 6, 9가 든 자리의 수만큼 손뼉을 친다
const claps = n => [...String(n)].filter(c => '369'.includes(c)).length;
// 사람 p명이 1부터 upto까지 돌아가며 할 때 자리마다 [손뼉 치는 차례, 모든 차례, 손뼉 수]
function seats(p, upto) {
  const t = Array.from({length: p}, () => [0, 0, 0]);
  for (let n = 1; n <= upto; n++) { const s = t[(n - 1) % p], c = claps(n); s[0] += c > 0; s[1]++; s[2] += c; }
  return t;
}
const rate = s => s[1] ? 100 * s[0] / s[1] : 0;
const spread = (p, upto) => { const r = seats(p, upto).map(rate); return Math.max(...r) - Math.min(...r); };
if (typeof module !== 'undefined') module.exports = {claps, seats, rate, spread};
