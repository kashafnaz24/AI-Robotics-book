// @ts-check
// `@type` JSDoc annotations allow IDEs and type-checking tools to autocomplete
import {themes as prismThemes} from 'prism-react-renderer';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'AI Robotics: From Foundations to Advanced Humanoid Systems',
  tagline: 'A Comprehensive Textbook on Artificial Intelligence and Robotics',
  favicon: 'img/book-icon.png', // Updated to book-like icon

  // Set the production url of your site here
  url: 'https://ai-robotics-textbook.com',
  // Set the /<baseUrl>/ pathname under which your site is served
  // For GitHub pages deployment, it is often '/<projectName>/'
  baseUrl: '/',

  // GitHub pages deployment config.
  organizationName: 'ai-robotics-textbook', // Usually your GitHub org/user name.
  projectName: 'ai-robotics-textbook', // Usually your repo name.

  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'warn',

  // Even if you don't use internationalization, you can use this field to set
  // useful metadata like html lang. For example, if your site is Chinese, you
  // may want to replace "en" with "zh-Hans".
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          sidebarPath: './sidebars.js',
          // Remove this to remove the "edit this page" links for book format
          editUrl: null,
          routeBasePath: '/', // Serve docs at root for book format
        },
        blog: false, // Disable blog for book format
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      // Replace with your project's social card
      image: 'img/ai-robotics-book-cover.jpg',
      navbar: {
        title: 'AI Robotics Textbook',
        logo: {
          alt: 'AI Robotics Textbook',
          src: 'img/book-logo.png', // Updated to book-like logo
        },
        items: [
          {
            type: 'doc',
            docId: 'intro',
            position: 'left',
            label: 'Read Book',
          },
          {
            href: 'https://github.com/ai-robotics-textbook/ai-robotics-textbook',
            label: 'GitHub',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'light', // Changed to light for book-like appearance
        links: [
          {
            title: 'Textbook',
            items: [
              {
                label: 'Table of Contents',
                to: '/intro',
              },
              {
                label: 'Chapter 1: Introduction',
                to: '/intro',
              },
            ],
          },
          {
            title: 'Resources',
            items: [
              {
                label: 'Exercises',
                href: '/exercises',
              },
              {
                label: 'Projects',
                href: '/projects',
              },
            ],
          },
          {
            title: 'Legal',
            items: [
              {
                label: 'Copyright',
                href: '/copyright',
              },
              {
                label: 'License',
                href: '/license',
              },
            ],
          },
        ],
        copyright: `Copyright © ${new Date().getFullYear()} AI Robotics: From Foundations to Advanced Humanoid Systems. All rights reserved.`,
      },
      prism: {
        theme: prismThemes.github,
        darkTheme: prismThemes.dracula,
      },
      algolia: {
        // The application ID provided by Algolia
        appId: 'YOUR_APP_ID',
        // Public API key: it is safe to commit it
        apiKey: 'YOUR_SEARCH_API_KEY',
        indexName: 'ai-robotics-textbook',
        contextualSearch: true,
      },
    }),
};

export default config;