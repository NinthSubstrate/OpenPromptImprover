// Holds every engine to the method it is named after. Runs the app's own code, without a browser.
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import vm from 'node:vm';

const app = await readFile(new URL('../index.html', import.meta.url), 'utf8');
const between = (from, to) => {
  const a = app.indexOf(from), b = app.indexOf(to, a);
  assert.ok(a >= 0 && b > a, `${from} was not found`);
  return app.slice(a, b);
};
const state = {
  engineId: 'meta_prompt', templateId: 'clear_prompt', targetModel: 'General LLM', combineMode: 'OFF', autoCount: 2, manualIds: [], agentMode: 'OFF', agentMaxIter: 3,
  agentTools: '', agentStop: '', activeLayers: [], saverLevel: 'OFF', extraConstraint: '', fewShot: [], more: { facts: {}, rules: [] }, customTemplates: [], customPipelines: [], customEngines: [],
  wrapperTags: ['ROLE', 'CONTEXT', 'TASK', 'CONSTRAINTS', 'REASONING', 'EDGE_CASES', 'VERIFICATION', 'OUTPUT_FORMAT']
};
const lib = vm.runInNewContext(`
  const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
  const estTokens = s => String(s || '').trim().split(/\\s+/).length;
  ${between('  const TECHNIQUES = [', '  /* ==================== PERSISTENCE')}
  ${between('  function compressText(', '  /* ==================== WORD-BY-WORD DIFF')}
  ({ TECHNIQUES, METHODS, METHOD, ACADEMY_LESSONS, KINDS, engineDirective, resolveSynergy, compilePromptLocal })`, { state });
const make = (id, more = {}) => {
  Object.assign(state, { engineId: id, templateId: 'architectural_xml', combineMode: 'OFF' }, more);
  return lib.compilePromptLocal('Write a launch post for our new running shoe.').prompt;
};
const says = (id, ...parts) => { for (const part of parts) assert.match(lib.engineDirective(id), part, `${id} is missing ${part}`); };

test('every engine has its own instruction, a kind and, where there is a paper, a source', () => {
  assert.equal(lib.METHODS.length, lib.TECHNIQUES.length);
  assert.equal(new Set(lib.METHODS.map(m => m[3])).size, lib.TECHNIQUES.length);
  for (const t of lib.TECHNIQUES) {
    const m = lib.METHOD[t.id];
    assert.ok(m && lib.KINDS[m.kind], t.id);
    assert.match(m.source, /^(\d{4}\.\d{5}|https:\/\/.+|)$/, t.id);
    assert.notEqual(m.text, t.tagline, `${t.id} sends its description instead of an instruction`);
    assert.ok(make(t.id).includes(m.text), `${t.id} does not reach the prompt`);
    if (t.id !== 'meta_prompt') assert.ok(make(t.id, { templateId: 'clear_prompt' }).includes(m.text), `${t.id} does not reach Clear Prompt`);
  }
});

test('the short published prompts are used word for word', () => {
  says('emotion_prompt', /^This is very important to my career\.$/);
  says('rar', /^Rephrase and expand the question, and respond\.$/);
  says('thot', /^Walk me through this context in manageable parts step by step, summarizing and analyzing as we go\./);
  says('plan_and_solve', /^Let's first understand the problem, extract relevant variables and their corresponding numerals, and make a plan\. Then, let's carry out the plan, calculate intermediate variables/);
  says('analogous', /^Recall three relevant and distinct problems\. For each problem, describe it and explain the solution\./);
});

test('each named framework has every one of its parts', () => {
  const parts = { costar: ['Context', 'Objective', 'Style', 'Tone', 'Audience', 'Response'], risen: ['Role', 'Instructions', 'Steps', 'End goal', 'Narrowing'], crispe: ['Capacity and role', 'Insight', 'Statement', 'Personality', 'Experiment'],
    rtf: ['Role', 'Task', 'Format'], care: ['Context', 'Action', 'Result', 'Example'], tag_framework: ['Task', 'Action', 'Goal'], clear_framework: ['Concise', 'Logical', 'Explicit', 'Adaptive', 'Reflective'] };
  for (const [id, names] of Object.entries(parts)) says(id, ...names.map(n => new RegExp(`(^|[\\n .])${n}: `)));
});

test('multi-step methods keep their defining step', () => {
  says('chain_of_density', /five rounds/, /one to three specific entities/, /without making it longer/);
  says('cove', /without looking back at the draft/);
  says('self_consistency', /five separate times/, /most often/);
  says('step_back', /more general question/);
  says('least_to_most', /use each answer in the next/);
  says('sot', /3 to 10 numbered points of 3 to 5 words/);
  says('s2a', /using only your rewrite/);
  says('pot', /write a short program/i, /Run it/);
  says('delimiter_hardening', /<untrusted_data>\n[\s\S]+\n<\/untrusted_data>/);
  says('gepa', /best on at least one case/);
  says('opro', /every version so far with its score, lowest first/);
  says('dgm_self_improve', /still works, including weaker ones/);
});

test('methods that score versions say so, and are never added as a companion', () => {
  for (const id of ['gepa', 'miprov2', 'textgrad', 'opro', 'ape', 'protegi', 'promptbreeder', 'evoprompt', 'promptwizard', 'simba', 'copro', 'bootstrap_fewshot', 'grips', 'spo', 'bpo', 'promptist', 'directional_stimulus', 'lats', 'adas_meta_agent', 'aflow_workflow', 'dgm_self_improve'])
    assert.equal(lib.METHOD[id].kind, 3, id);
  for (const t of lib.TECHNIQUES) {
    Object.assign(state, { engineId: t.id, templateId: t.tpl, combineMode: 'AUTO', autoCount: 3 });
    for (const c of lib.resolveSynergy(t.id, 'Fix the bug in our API and test it').companions) assert.ok(lib.METHOD[c.spec.id].kind < 3, `${t.id} + ${c.spec.id}`);
  }
});

test('our own ratings and labels stay out of the prompt', () => {
  for (const t of lib.TECHNIQUES) assert.doesNotMatch(make(t.id, { templateId: t.tpl, combineMode: 'AUTO', autoCount: 3 }), /\bEv \d|\bFit \d|score="|Optimization Engine|synergy/i, t.id);
});

test('lessons agree with the papers', () => {
  const lesson = id => { const l = lib.ACADEMY_LESSONS.find(x => x.id === id); return `${l.title} ${l.summary} ${l.opts[l.ans]}`; };
  assert.match(lesson('opt_gepa'), /best on at least one example/);
  assert.match(lesson('opt_cod'), /Chain-of-Density[\s\S]*without making it longer/);
  assert.match(lesson('lp_dgm'), /even if it scores lower/);
});

test('METACEPTION and Say No First are off unless someone turns one on, and then come last', () => {
  const text = { metaception: lib.METHOD.metaception.text, say_no_first: lib.METHOD.say_no_first.text }, off = { metaEnding: false, sayNo: false, agentMode: 'OFF' };
  const has = out => Object.keys(text).filter(k => out.includes(text[k]));
  for (const templateId of ['clear_prompt', 'architectural_xml']) {
    assert.deepEqual(has(make('meta_prompt', { ...off, templateId })), []);
    for (const [id, more, want] of [['metaception', {}, 'metaception'], ['say_no_first', {}, 'say_no_first'], ['cove', { metaEnding: true }, 'metaception'], ['cove', { sayNo: true }, 'say_no_first'], ['say_no_first', { metaEnding: true }, 'say_no_first']]) {
      const out = make(id, { ...off, templateId, agentMode: 'PLAN_ACT_VERIFY', ...more });
      assert.deepEqual(has(out), [want], 'only one, because one says to answer and the other to refuse');
      assert.equal(out.split(text[want]).length, 2, 'once');
      assert.ok(out.trimEnd().replace(/\n<\/read_this_last>$/, '').endsWith(text[want]), `${id} in ${templateId}`);
    }
  }
  Object.assign(state, off);
});

test('neither is on at launch, even after it was used last time', () => {
  const load = vm.runInNewContext(`const localStorage = { getItem: () => null }, clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
    ${between('  const TECHNIQUES = [', '  /* ==================== PERSISTENCE')}
    ${between('  const defaultState = ', '  let state = (() => {')}
    sanitizeLoadedState`, { DEFAULT_SKILLS: [], DEFAULT_CASES: [], DEFAULT_MODELS: {}, OLD_DEFAULTS: [], uid: () => 'x' });
  for (const saved of [null, { metaEnding: true }, { sayNo: true }, { engineId: 'metaception' }, { engineId: 'say_no_first' }]) {
    const s = load(saved);
    assert.deepEqual([s.metaEnding, s.sayNo, s.engineId], [false, false, 'meta_prompt']);
  }
  assert.equal(load({ engineId: 'cove' }).engineId, 'cove', 'other engines are remembered');
});

test('Say No First refuses, challenges answers and has a way out', () => says('say_no_first', /^Start by saying no\./, /up to three questions/, /wait for my answers/, /Challenge my answers/, /Yes, ready/, /go anyway/));

test('a draft that sets its own format wins over the blueprint\'s format', () => {
  state.engineId = 'meta_prompt'; state.templateId = 'clear_prompt'; state.metaEnding = false;
  for (const raw of ['Write a haiku about lions. Do not use any commas.', 'Summarize this report in exactly 4 bullet points', 'Write a blog post about tea in all lowercase letters', 'Write an email to my boss in under 80 words', 'Explain tides. Your answer must end with "The end."']) {
    const out = lib.compilePromptLocal(raw).prompt;
    assert.match(out, /They win over anything else in this prompt/, raw);
    assert.doesNotMatch(out, /ask me about it before you start|Start with the answer, then|three to five bullets|400 to 600 words|under 150 words/, raw);
  }
  for (const raw of ['write an email to my landlord', 'plan a trip', 'fix my code', 'write a blog post about our product', 'explain how black holes work']) assert.doesNotMatch(lib.compilePromptLocal(raw).prompt, /They win over anything else/, raw);
});

test('our own untested methods are labeled weak, and nothing else is', () => {
  assert.deepEqual(Object.keys(lib.METHOD).filter(id => lib.METHOD[id].kind === 4).sort(), ['metaception', 'say_no_first']);
  assert.equal(lib.KINDS[4][0], 'Weak, experimental');
});
