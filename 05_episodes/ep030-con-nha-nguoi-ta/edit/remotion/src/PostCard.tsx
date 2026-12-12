import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

// Floating social-post card shown during sh020 (the iPhone post My is
// reading). Shapes only — NO readable text anywhere on the card, per the
// "no readable phone-screen text" rule. A post header (avatar + grey bars),
// a photo area with a plain phone glyph on a warm gradient, and an action
// row of outline circles. Floats gently and fades in/out with the shot.
export const PostCard: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const enter = spring({
    frame,
    fps,
    config: {damping: 15, mass: 0.6},
    durationInFrames: 12,
  });
  const fadeOut = interpolate(frame, [141, 153], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const bob = Math.sin(frame * 0.055) * 9;
  return (
    <div
      style={{
        position: 'absolute',
        left: 700,
        top: 300,
        width: 330,
        height: 440,
        backgroundColor: 'white',
        borderRadius: 28,
        boxShadow: '0 18px 50px rgba(0,0,0,0.35)',
        padding: 22,
        opacity: fadeOut,
        transform: `rotate(-2deg) translateY(${bob}px) scale(${0.92 + 0.08 * enter})`,
      }}
    >
      {/* post header: avatar + grey bars (no text) */}
      <div style={{display: 'flex', alignItems: 'center', gap: 14}}>
        <div
          style={{
            width: 54,
            height: 54,
            borderRadius: '50%',
            background: 'linear-gradient(135deg, #e8b4a0, #c98d6b)',
            flexShrink: 0,
          }}
        />
        <div style={{display: 'flex', flexDirection: 'column', gap: 9}}>
          <div style={{width: 150, height: 16, borderRadius: 8, backgroundColor: '#d8d8d8'}} />
          <div style={{width: 100, height: 12, borderRadius: 6, backgroundColor: '#e3e3e3'}} />
        </div>
      </div>
      <div style={{width: 64, height: 6, borderRadius: 3, backgroundColor: '#F59E0B', marginTop: 16}} />
      {/* photo area: phone glyph on a warm gradient */}
      <div
        style={{
          marginTop: 16,
          width: '100%',
          height: 238,
          borderRadius: 18,
          background: 'linear-gradient(155deg, #f6e3cd 0%, #eed3b8 55%, #e3c39e 100%)',
          position: 'relative',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <div
          style={{
            width: 102,
            height: 190,
            backgroundColor: '#202024',
            borderRadius: 16,
            position: 'relative',
            boxShadow: '0 10px 24px rgba(0,0,0,0.30)',
          }}
        >
          <div
            style={{
              position: 'absolute',
              inset: 7,
              backgroundColor: '#3a3a41',
              borderRadius: 11,
            }}
          />
          <div
            style={{
              position: 'absolute',
              top: 12,
              left: 12,
              width: 34,
              height: 34,
              backgroundColor: '#2c2c31',
              borderRadius: 10,
              display: 'flex',
              flexWrap: 'wrap',
              alignItems: 'center',
              justifyContent: 'center',
              gap: 3,
              padding: 4,
            }}
          >
            {[0, 1, 2].map((i) => (
              <div key={i} style={{width: 9, height: 9, borderRadius: '50%', backgroundColor: '#55555e'}} />
            ))}
          </div>
        </div>
      </div>
      {/* action row: outline circles + bookmark bar (no text) */}
      <div style={{display: 'flex', alignItems: 'center', gap: 16, marginTop: 18}}>
        {[0, 1, 2].map((i) => (
          <div
            key={i}
            style={{width: 32, height: 32, borderRadius: '50%', border: '3px solid #cfcfcf'}}
          />
        ))}
        <div style={{width: 22, height: 30, borderRadius: 6, backgroundColor: '#d8d8d8', marginLeft: 'auto'}} />
      </div>
    </div>
  );
};
