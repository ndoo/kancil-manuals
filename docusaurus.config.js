// @ts-check

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Perodua Kancil Manuals',
  tagline: 'Factory manuals for the Perodua Kancil, 1990-2009',
  url: 'https://ndoo.github.io',
  baseUrl: '/kancil-manuals/',
  trailingSlash: false,
  organizationName: 'ndoo',
  projectName: 'kancil-manuals',
  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  i18n: {defaultLocale: 'en', locales: ['en']},
  future: {v4: true, faster: true},
  markdown: {
    // Plain .md is parsed as CommonMark, so "<" and "{" in specification text need no escaping.
    format: 'detect',
    hooks: {onBrokenMarkdownLinks: 'throw', onBrokenMarkdownImages: 'throw'},
  },
  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          routeBasePath: '/',
          sidebarPath: './sidebars.js',
          exclude: ['**/figures/**'],
        },
        blog: false,
        theme: {customCss: './src/css/custom.css'},
      }),
    ],
  ],
  plugins: [
    ['@docusaurus/plugin-client-redirects', {redirects: require('./data/redirects.json')}],
  ],
  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        indexBlog: false,
        docsRouteBasePath: '/',
        highlightSearchTermsOnTargetPage: true,
        searchResultLimits: 12,
        searchResultContextMaxLength: 80,
        searchContextByPaths: ['1990-2001', '2002-2009', 'parts'],
        hideSearchBarWithNoSearchContext: false,
      },
    ],
  ],
  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      navbar: {
        title: 'Kancil Manuals',
        items: [
          {type: 'docSidebar', sidebarId: 'mk1', position: 'left', label: '1990-2001'},
          {type: 'docSidebar', sidebarId: 'mk2', position: 'left', label: '2002-2009'},
          {type: 'docSidebar', sidebarId: 'parts', position: 'left', label: 'Parts Catalogue'},
          {href: 'https://github.com/ndoo/kancil-manuals', label: 'GitHub', position: 'right'},
        ],
      },
      docs: {sidebar: {hideable: true, autoCollapseCategories: true}},
      tableOfContents: {minHeadingLevel: 2, maxHeadingLevel: 4},
    }),
};

export default config;
