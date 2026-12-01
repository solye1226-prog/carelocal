import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const code = fs.readFileSync(new URL('../assets/article-ad-safety.js', import.meta.url), 'utf8');
function environment({host='hospital.hbuby.com', width=390, unitWidth=300, count=1, present=true}={}) {
  const state = {scripts: [], callback: null, disconnects: 0, pushes: 0};
  const unit = {getBoundingClientRect: () => ({width: unitWidth})};
  const placement = {querySelector: () => unit, getBoundingClientRect: () => ({width: 300})};
  class Observer {
    constructor(callback) { state.callback=callback; }
    observe() {}
    disconnect() { state.disconnects++; }
  }
  const window = {innerWidth: width, IntersectionObserver: Observer, adsbygoogle: {push: () => state.pushes++}};
  const document = {
    readyState: 'complete',
    querySelector: () => present ? placement : null,
    querySelectorAll: () => new Array(count),
    createElement: () => ({addEventListener: (type, callback) => { state[type] = callback; }}),
    head: {appendChild: script => state.scripts.push(script)},
  };
  vm.runInNewContext(code, {window,document,location:{hostname:host},IntersectionObserver:Observer});
  return state;
}
test('local/preview, missing placements and multiple units never request ads', () => {
  for (const options of [{host:'127.0.0.1'},{host:'carelocal.pages.dev'},{present:false},{count:2}]) {
    const state=environment(options);
    assert.equal(state.scripts.length,0);
    assert.equal(state.callback,null);
  }
});
test('request only near the placement and at most once, including duplicate observer callbacks', () => {
  const state=environment();
  state.callback([{isIntersecting:false}]);
  assert.equal(state.scripts.length,0);
  state.callback([{isIntersecting:true}]);
  state.callback([{isIntersecting:true}]);
  assert.equal(state.scripts.length,1);
  assert.equal(state.disconnects,1);
  assert.equal(state.pushes,0);
  state.load();
  assert.equal(state.pushes,1);
  assert.match(state.scripts[0].src, /client=ca-pub-2258793659580551$/);
});
test('do not request a 300px creative when viewport or unit is too narrow', () => {
  for (const options of [{width:280},{unitWidth:280}]) {
    const state=environment(options);
    state.callback([{isIntersecting:true}]);
    assert.equal(state.scripts.length,0);
  }
});
test('loader failure never schedules a retry or creates another request', () => {
  const state=environment();
  state.callback([{isIntersecting:true}]);
  assert.equal(state.error,undefined);
  state.callback([{isIntersecting:true}]);
  assert.equal(state.scripts.length,1);
  assert.equal(state.pushes,0);
});
