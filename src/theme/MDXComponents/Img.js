import React from 'react';
import Img from '@theme-original/MDXComponents/Img';

// A figure is shown scaled to the text column; its link opens the full-size scan in a new tab.
export default function ImgWrapper(props) {
  return (
    <a href={props.src} target="_blank" rel="noopener noreferrer" className="figure-link">
      <Img {...props} />
    </a>
  );
}
