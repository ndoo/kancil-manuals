import React from 'react';
import Head from '@docusaurus/Head';
import {useDoc} from '@docusaurus/plugin-content-docs/client';
import Layout from '@theme-original/DocItem/Layout';

// A page not written in the site language names its own in the front matter (`lang: ms`).
export default function LayoutWrapper(props) {
  const {frontMatter} = useDoc();
  return (
    <>
      {frontMatter.lang && (
        <Head>
          <html lang={frontMatter.lang} />
        </Head>
      )}
      <Layout {...props} />
    </>
  );
}
