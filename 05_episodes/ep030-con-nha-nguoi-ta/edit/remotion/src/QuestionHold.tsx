import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {CaptionContainer} from './CaptionContainer';
import {inter} from './fonts';
import {fitFontSize} from './utils';

// Closing-question hold: the full question burned in for the final 1.5s
// of the master (script.md sh060: "Câu hỏi burn-in, giữ 1,5s cuối").
// Same zone as the Boxed captions (CaptionContainer), black rounded box,
// white lowercase text — the question the viewer is left with.
const LINES = [
  'còn bạn, bạn gửi tiền',
  'về cho bố mẹ, hay bố mẹ',
  'vẫn gửi cho bạn?',
];

export const QuestionHold: React.FC = () => {
  const frame = useCurrentFrame();
  const {width} = useVideoConfig();
  const fadeIn = interpolate(frame, [0, 6], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const fontSize = fitFontSize(LINES[0], width * 0.88, 60);
  return (
    <CaptionContainer>
      <div
        style={{
          fontFamily: inter.fontFamily,
          fontWeight: 900,
          fontSize,
          lineHeight: 1.45,
          textAlign: 'center',
          color: 'white',
          backgroundColor: 'rgba(0,0,0,0.88)',
          borderRadius: 26,
          padding: '0.4em 0.7em',
          opacity: fadeIn,
        }}
      >
        {LINES.map((ln, i) => (
          <div key={i}>{ln}</div>
        ))}
      </div>
    </CaptionContainer>
  );
};
