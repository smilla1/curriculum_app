class Rekorder extends AudioWorkletProcessor {
  process(ein) { if (ein[0] && ein[0][0]) this.port.postMessage(ein[0][0].slice()); return true; }
}
registerProcessor("rekorder", Rekorder);
