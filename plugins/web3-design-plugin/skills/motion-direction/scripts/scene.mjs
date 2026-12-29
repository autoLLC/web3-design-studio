/**
 * Scene progress for native scrolling. No DOM work at import time.
 * The application supplies the reading order, art, renderer and motion policy.
 */
function number(value) {
  if (!Number.isFinite(value)) throw new TypeError("Expected a finite number");
  return value;
}
function unit(value) { return Math.min(1, Math.max(0, number(value))); }

/** A section enters at the lower edge of the viewport and leaves at the top. */
export function passage(top, height, viewportHeight) {
  if (number(height) < 0 || number(viewportHeight) <= 0) throw new RangeError("Invalid geometry");
  return unit((viewportHeight - number(top)) / (viewportHeight + height));
}

/** Map one interval to 0..1. Reverse the endpoints to reverse the response. */
export function phase(progress, start, end) {
  number(progress); number(start); number(end);
  if (end === start) throw new RangeError("A phase needs a nonzero interval");
  return unit((progress - start) / (end - start));
}

/**
 * Compile sorted [progress, value] stops. Equal adjacent values hold a pose.
 * Easing is applied locally. Use linear interpolation for directly held input.
 */
export function track(stops, ease = t => t * t * (3 - 2 * t)) {
  if (!Array.isArray(stops) || stops.length < 2 || typeof ease !== "function")
    throw new TypeError("Expected two or more stops and an easing function");
  let last = -Infinity;
  const frames = stops.map(pair => {
    if (!Array.isArray(pair) || pair.length !== 2) throw new TypeError("Expected a pair");
    const t = number(pair[0]), v = number(pair[1]);
    if (t < 0 || t > 1 || t <= last) throw new RangeError("Stops must increase within 0..1");
    last = t;
    return [t, v];
  });
  return progress => {
    const p = unit(progress);
    if (p <= frames[0][0]) return frames[0][1];
    for (let i = 1; i < frames.length; i++) {
      const [b, end] = frames[i], [a, start] = frames[i - 1];
      if (p === b) return end;
      if (p < b) return start === end ? end : start + (end - start) * number(ease(phase(p, a, b)));
    }
    return frames[frames.length - 1][1];
  };
}

/**
 * Observe a natural-flow section. Render receives {progress, reduced, visible}.
 * A reduced render must display the complete static design with all actions.
 * Call refresh after position-only changes. Call destroy when unmounting.
 */
export function observeScene(section, render) {
  const doc = section?.ownerDocument;
  const w = doc?.defaultView;
  if (!w || typeof section.getBoundingClientRect !== "function" || typeof render !== "function")
    throw new TypeError("Expected a mounted section and a render function");
  const media = w.matchMedia("(prefers-reduced-motion: reduce)");
  const cleanups = [];
  let gone = false, frame = null, previous = null;
  function cancel() {
    if (frame !== null) w.cancelAnimationFrame(frame);
    frame = null;
  }
  function paint() {
    cancel();
    if (gone) return;
    const {top, height} = section.getBoundingClientRect();
    const viewport = Math.max(1, w.visualViewport?.height || w.innerHeight);
    const offset = w.visualViewport?.offsetTop || 0;
    const adjusted = top - offset;
    const progress = passage(adjusted, height, viewport);
    const reduced = media.matches;
    const visible = !doc.hidden && height > 0 && adjusted < viewport && adjusted + height > 0;
    if (!visible && previous && !previous.visible && previous.reduced === reduced && previous.progress === progress) return;
    previous = {progress, reduced, visible};
    render({...previous});
  }
  function refresh() {
    if (!gone && frame === null && !doc.hidden) frame = w.requestAnimationFrame(paint);
  }
  function listen(target, type, fn) {
    if (!target) return;
    target.addEventListener(type, fn, {passive:true});
    cleanups.push(() => target.removeEventListener(type, fn));
  }
  function destroy() {
    gone = true;
    cancel();
    for (const stop of cleanups.splice(0)) stop();
  }
  try {
    listen(w, "scroll", refresh);
    listen(w, "resize", refresh);
    listen(w, "pageshow", refresh);
    listen(w.visualViewport, "resize", refresh);
    listen(w.visualViewport, "scroll", refresh);
    listen(doc, "visibilitychange", paint);
    listen(media, "change", paint);
    if (w.ResizeObserver) {
      const ro = new w.ResizeObserver(refresh);
      cleanups.push(() => ro.disconnect());
      ro.observe(section);
      if (doc.body && doc.body !== section) ro.observe(doc.body);
    }
    paint();
    return {refresh, destroy};
  } catch (error) {
    destroy();
    throw error;
  }
}
