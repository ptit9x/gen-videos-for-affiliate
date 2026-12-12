import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {inter} from './fonts';

// Big title overlay at the top of the frame for the first seconds of the
// video (e.g. episode title). Rendered only when the `title` prop is set.
// Sits in the top band, clear of the Boxed captions lower down the frame.
export const TitleCard: React.FC<{text: string; accent: string; durationInFrames: number}> = ({
  text,
  accent,
  durationInFrames,
}) => {
  const frame = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const enter = spring({frame, fps, config: {damping: 16, mass: 0.6}, durationInFrames: 10});
  const fadeOut = interpolate(frame, [durationInFrames - 8, durationInFrames], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  return (
    <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center', opacity: fadeOut}}>
      <div
        style={{
          marginTop: height * 0.09,
          fontFamily: inter.fontFamily,
          fontWeight: 900,
          fontSize: width * 0.115,
          lineHeight: 1.15,
          textTransform: 'uppercase',
          textAlign: 'center',
          color: 'white',
          WebkitTextStroke: `${Math.max(4, width * 0.007)}px black`,
          paintOrder: 'stroke fill',
          textShadow: '0 6px 24px rgba(0,0,0,0.6)',
          letterSpacing: '0.01em',
          transform: `scale(${0.85 + 0.15 * enter})`,
        }}
      >
        {text}
      </div>
      <div
        style={{
          marginTop: height * 0.015,
          width: width * 0.22 * enter,
          height: height * 0.008,
          borderRadius: height * 0.004,
          backgroundColor: accent,
        }}
      />
    </AbsoluteFill>
  );
};
