# Capture and rendering

## Match pointer, crop and content

Record the viewport coordinates of the control at the instant of action. If CSS width is 390 and capture width is 1170 pixels, a point at 130 CSS pixels starts at pixel 390. Subtract the left crop in capture pixels, multiply by the edit's image scale and add the layer offset. Repeat on the vertical axis. Apply rotation and perspective through the same transform as the screen. Recheck registration after every responsive reflow. A pointer landing outside a control makes even a genuine demonstration look fabricated.

For portrait, preserve input and outcome in the vertical reading path. For square, isolate one detail and the evidence below it. For wide shots, let context and result share the frame. Do not hide original UI warnings underneath an overlay. Preview the actual crop at a typical phone display width.

## Deterministic sequencing

In a Remotion project, bind presentation to the local frame and configured fps. Preload licensed assets, freeze observations before rendering, seed random events and ensure actions have stable endpoints. Replace wall-clock effects with frame values. Example inside a composition with the standard imports available:

```tsx
const frame = useCurrentFrame()
const {fps} = useVideoConfig()
const progress = interpolate(frame, [0, Math.round(fps * 0.36)], [0, 1], {
  extrapolateLeft: "clamp",
  extrapolateRight: "clamp",
  easing: Easing.out(Easing.cubic)
})
const offset = (1 - progress) * 16
return <div style={{transform: "translateY(" + offset + "px)"}}>{children}</div>
```

Keep the receipt state tied to the recorded event. The animation conveys attention and cannot create a success condition. Compare one frame from two renders to catch unstable data. Consult [Remotion frame animation](https://www.remotion.dev/docs/animating-properties) for current APIs.

## Audio and output

Use silence when no authorized audio is available. Check distribution rights for the audience and territory. For provided or cleared music, mark transients, rests and section changes by listening. Map seconds to frames with round(seconds × fps). Start from the event cue and adjust the edit only if it remains legible. Never infer tempo from clip length. Use a separate cue list for each edit.

Keep alerts distinguishable from celebratory sound. Caption speech, duck other tracks and check both headphones and small speakers. A working mix target can be around −14 integrated LUFS and at most −1 dBTP when the delivery spec permits. Inspect the actual encoded result.

For broad preview compatibility, consider MP4 with H.264, 4:2:0 and AAC when sound exists. Match the motion cadence to the source. Use high-resolution masters only when the source and brief warrant them. Keep a poster with visible qualifiers. Inspect it separately from frame one.
