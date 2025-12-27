import React from 'react';
import Layout from '@theme/Layout';
import clsx from 'clsx';

import styles from './BookLayout.module.css';
import ChapterNavigation from './ChapterNavigation';

export default function BookLayout(props) {
  const { children, title, description } = props;

  return (
    <Layout title={title} description={description}>
      <div className={styles.bookLayout}>
        <main className={styles.bookMain}>
          <div className={styles.bookContent}>
            {children}
            <ChapterNavigation />
          </div>
        </main>
      </div>
    </Layout>
  );
}