// ep029 'Bạn Vay Tiền' — Remotion composition for master v2 (captions on
// the uncaptioned master). Single style: Boxed (house default, Richard 15/11).
// Source: public/video.mp4 = edit/master-v2-nocap.mp4 (37.43s, 1080x1920,
// already cropped, loudnormed, laugh burst mixed in). Captions:
// public/captions.json (78 word captions, cues 1-5 only — sh060 closing
// question removed 12/12, it appears once in the QuestionHold box; from Whisper
// word timestamps + energy-anchored onsets + dub alignments).
// Title is NOT rendered here — it is burned with ffmpeg drawtext (92px,
// ep028 v7 spec) in the final assembly pass. Extras in CaptionedVideo:
// floating iPhone-post card during sh020 (frames 189-341) and the
// closing-question hold for the final ~3s (frames 1033-1122, v2 +1.5s
// frozen last frame; box position/style unchanged from v1).
// Render muted in chunks of <=287 frames with 1 worker, then mux the
// nocap audio stream back with ffmpeg -c:a copy so the audio is
// bit-identical to the nocap master; only captions/graphics are added.
import React from 'react';
import {
  CalculateMetadataFunction,
  Composition,
  staticFile,
} from 'remotion';
import {CaptionedVideo, CaptionedVideoProps} from './CaptionedVideo';

const calculateMetadata: CalculateMetadataFunction<CaptionedVideoProps> =
  async ({props}) => {
    const meta = await fetch(staticFile('meta.json')).then((r) => r.json());
    const captions = await fetch(staticFile('captions.json')).then((r) =>
      r.json(),
    );
    return {
      durationInFrames: Math.max(1, Math.round(meta.duration * meta.fps)),
      fps: meta.fps,
      width: meta.width,
      height: meta.height,
      props: {...props, src: meta.src ?? props.src, captions},
    };
  };

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Boxed"
      component={CaptionedVideo}
      durationInFrames={854}
      fps={30}
      width={1080}
      height={1920}
      defaultProps={{
        src: 'video.mp4',
        captions: [],
        captionStyle: 'boxed',
        accent: '#F59E0B',
        title: '',
        titleSeconds: 2,
      }}
      calculateMetadata={calculateMetadata}
    />
  );
};
