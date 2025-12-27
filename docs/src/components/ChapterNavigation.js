import React from 'react';
import Link from '@docusaurus/Link';
import { useDoc } from '@docusaurus/plugin-content-docs/client';

import styles from './ChapterNavigation.module.css';

export default function ChapterNavigation(props) {
  const { metadata } = useDoc();
  const { previous, next } = metadata;

  return (
    <div className={styles.chapterNavigation}>
      <div className={styles.navigationContainer}>
        {previous && (
          <div className={styles.previousLink}>
            <h4>Previous</h4>
            <Link to={previous.permalink}>
              <span className={styles.arrow}>← </span>
              {previous.title}
            </Link>
          </div>
        )}

        {next && (
          <div className={styles.nextLink}>
            <h4>Next</h4>
            <Link to={next.permalink}>
              {next.title}
              <span className={styles.arrow}> →</span>
            </Link>
          </div>
        )}
      </div>
    </div>
  );
}