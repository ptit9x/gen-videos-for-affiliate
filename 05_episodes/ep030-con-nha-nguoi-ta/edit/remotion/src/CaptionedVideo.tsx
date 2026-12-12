import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import type {Caption} from '@remotion/captions';
import {msToFrame, Page, pageByWords} from './utils';
import {OneWord} from './styles/OneWord';
import {ThreeWords} from './styles/ThreeWords';
import {Kinetic} from './styles/Kinetic';
import {Highlight} from './styles/Highlight';
import {Karaoke} from './styles/Karaoke';
import {Boxed} from './styles/Boxed';
import {TitleCard} from './TitleCard';
import {QuestionHold} from './QuestionHold';

export type CaptionStyle =
  | 'one-word'
  | 'three-words'
  | 'kinetic'
  | 'highlight'
  | 'karaoke'
  | 'boxed';

export type CaptionedVideoProps = {
  src: string;
  captions: Caption[];
  captionStyle: CaptionStyle;
  accent: string;
  title?: string;
  titleSeconds?: number;
};

const WORDS_PER_PAGE: Record<CaptionStyle, number> = {
  'one-word': 1,
  'three-words': 3,
  kinetic: 4,
  highlight: 4,
  karaoke: 5,
  boxed: 3,
};

const STYLE_COMPONENTS: Record<CaptionStyle, React.FC<{page: Page; accent: string}>> = {
  'one-word': OneWord,
  'three-words': ThreeWords,
  kinetic: Kinetic,
  highlight: Highlight,
  karaoke: Karaoke,
  boxed: Boxed,
};

export const CaptionedVideo: React.FC<CaptionedVideoProps> = ({
  src,
  captions,
  captionStyle,
  accent,
  title = '',
  titleSeconds = 2,
}) => {
  const {fps} = useVideoConfig();
  const frame = useCurrentFrame();
  const titleFrames = Math.round(titleSeconds * fps);
  // No punch-in zoom: the old stepped windows (5.27-7.11s, 17.45-19.81s)
  // belonged to the 15/11 comparison render only. Captions overlay only.
  const scale = 1;
  const pages = React.useMemo(
    () => pageByWords(captions, WORDS_PER_PAGE[captionStyle]),
    [captions, captionStyle],
  );
  const StyleComponent = STYLE_COMPONENTS[captionStyle];
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          transform: `scale(${scale})`,
          transformOrigin: '50% 38%',
        }}
      >
        <OffthreadVideo src={staticFile(src)} />
      </div>
      {title ? (
        <Sequence from={0} durationInFrames={titleFrames}>
          <TitleCard text={title} accent={accent} durationInFrames={titleFrames} />
        </Sequence>
      ) : null}
      {pages.map((page, i) => {
        const from = msToFrame(page.startMs, fps);
        const durationInFrames = Math.max(1, msToFrame(page.endMs, fps) - from);
        return (
          <Sequence key={i} from={from} durationInFrames={durationInFrames}>
            <StyleComponent page={page} accent={accent} />
          </Sequence>
        );
      })}
      {/* Closing-question hold, final ~3s of the 37.433s master
          (frames 1033-1122). v2: Richard 12/12 asked for 1-2s longer;
          box position/style unchanged from v1, only held +1.5s over a
          frozen last frame (sh060 source tail 6.5-8.0s has a ghost
          dissolve ~7.5s, so it cannot be extended). Rendered last so
          it sits on top. */}
      <Sequence from={1029} durationInFrames={90}>
        <QuestionHold />
      </Sequence>
    </AbsoluteFill>
  );
};
