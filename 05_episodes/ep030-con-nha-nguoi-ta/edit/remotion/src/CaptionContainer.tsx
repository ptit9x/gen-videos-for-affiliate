import React from 'react';
import {AbsoluteFill, useVideoConfig} from 'remotion';

// Vertical platforms (Reels / TikTok / Shorts) cover the bottom ~25-30% of
// the frame with UI (caption, username, action rail). Captions sit above
// that zone; on landscape a smaller offset is enough.
// bottomInsetPx overrides the default bottom padding for one component
// only (ep029 master v2: Boxed dialogue captions moved down 240px —
// 384 -> 144 — so they clear the dog's face; QuestionHold keeps 384).
export const CaptionContainer: React.FC<{
  children: React.ReactNode;
  bottomInsetPx?: number;
}> = ({children, bottomInsetPx}) => {
  const {width, height} = useVideoConfig();
  const vertical = height > width;
  return (
    <AbsoluteFill
      style={{
        justifyContent: 'flex-end',
        alignItems: 'center',
        paddingLeft: width * 0.06,
        paddingRight: width * 0.06,
        paddingBottom: bottomInsetPx ?? (vertical ? height * 0.2 : height * 0.12),
      }}
    >
      {children}
    </AbsoluteFill>
  );
};
