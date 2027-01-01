/*! ORÆGN 📏 bench.js 0.1.0 · «Medí tu máquina»: duplicá nuestro Qwen y medilo en tu mano.
 *  MIT © 2027 Yæl Méndez · L:// Instituto Luterano Latinoamericano · #opensourceware
 *  What it does: runs the same small model the llm.store LAB and the ORÆGN voices use (Qwen3-0.6B, WebLLM, WebGPU)
 *  on YOUR device with a fixed prompt, measures tokens per second, and returns a record your passport can stamp.
 *  Pure rules here (no DOM, no clock): median, band, record. The page does the measuring.
 *  What it is not: a benchmark standard. The bands are our classroom rule, not an industry threshold.
 */
(function (root) {
  "use strict";
  const MODEL = "Qwen3-0.6B-q4f16_1-MLC";                      // same id as voices.js and the LAB
  const SOURCE = { weights: "https://huggingface.co/mlc-ai/Qwen3-0.6B-q4f16_1-MLC", weights_rev: "8c14ce481d4c692769976ad52afea453a102df19",
    base: "https://huggingface.co/Qwen/Qwen3-0.6B", license: "Apache-2.0", runtime: "https://esm.run/@mlc-ai/web-llm@0.2.89", approx_mb: 352 };
  const PROMPT = { es: "Explicá en tres frases qué es un modelo de lenguaje pequeño que corre en un teléfono. /no_think",
                   en: "Explain in three sentences what a small language model running on a phone is. /no_think" };
  const RUN = { warmup: 1, runs: 3, max_tokens: 128, temperature: 0, seed: 7 };
  // Our rule for the classroom (decode tokens per second). Evidence ≠ Authority: it informs, the student decides.
  const BANDS = [
    { min: 15, id: "fluida", es: "Conversa con soltura", en: "Talks fluently" },
    { min: 5, id: "despacio", es: "Conversa, despacio", en: "Talks, slowly" },
    { min: 1.5, id: "lenta", es: "Escribe, pero lento", en: "Writes, but slowly" },
    { min: 0, id: "no-alcanza", es: "No alcanza todavía", en: "Not enough yet" },
  ];
  const NOGPU = { id: "sin-webgpu", es: "Sin WebGPU en este navegador", en: "No WebGPU in this browser" };

  const num = (x) => (typeof x === "number" && isFinite(x) && x >= 0 ? x : null);
  function median(xs) { const a = xs.map(num).filter((x) => x != null).sort((p, q) => p - q); if (!a.length) return null;
    const m = a.length >> 1; return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; }
  const r2 = (x) => (x == null ? null : Math.round(x * 100) / 100);
  function band(decode) { if (decode == null) return NOGPU; return BANDS.find((b) => decode >= b.min); }

  /** one(reply, wall_s) → {decode, prefill, ttft, tokens} · prefers WebLLM's own usage.extra, falls back to wall clock */
  function one(reply, wall_s) {
    const u = (reply && reply.usage) || {}, x = u.extra || {}, tokens = num(u.completion_tokens);
    let decode = num(x.decode_tokens_per_s), from = "webllm";
    if (decode == null && tokens && num(wall_s)) { decode = tokens / wall_s; from = "wall"; }
    return { decode, prefill: num(x.prefill_tokens_per_s), ttft: num(x.time_to_first_token_s), tokens, from };
  }
  /** record(runs, meta) → what the passport keeps. runs = [one(...)] measured (warm-up excluded). */
  function record(runs, meta = {}) {
    if (!meta.webgpu) return { model: MODEL, webgpu: false, band: NOGPU.id, runs: 0, device: meta.device || null };
    const decode = r2(median(runs.map((r) => r.decode)));
    return { model: MODEL, webgpu: true, decode_tps: decode, prefill_tps: r2(median(runs.map((r) => r.prefill))),
      ttft_s: r2(median(runs.map((r) => r.ttft))), load_s: r2(num(meta.load_s)), runs: runs.length,
      band: band(decode).id, source: runs.every((r) => r.from === "webllm") ? "webllm" : "wall",
      device: meta.device || null, out: meta.out || null };
  }
  const api = { version: "0.1.0", MODEL, SOURCE, PROMPT, RUN, BANDS, NOGPU, median, band, one, record };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.BENCH = api;
})(typeof window !== "undefined" ? window : globalThis);
