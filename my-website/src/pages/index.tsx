import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
return (
<header className={clsx(styles.heroBanner)}>
<div className="container">
<span className={styles.badge}>AI • Robotics • Innovation</span>
<Heading as="h1" className={styles.heroTitle}>
AI Robotics Lab
</Heading>
<p className={styles.heroSubtitle}>
Learn Artificial Intelligence & Robotics with practical examples
</p>
<div className={styles.buttons}>
<Link
className={styles.primaryButton}
to="/docs/intro">
Start Learning 📘
</Link>
</div>
</div>
</header>
);
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Description will go into a meta tag in <head />">
      <HomepageHeader />
      <main>
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
