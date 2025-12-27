import type { ReactNode } from 'react';
import clsx from 'clsx';
import Heading from '@theme/Heading';
import styles from './styles.module.css';


const FeatureList = [
{
title: 'Smart Book Management',
description: 'Easily organize, manage, and explore your book collection in one place.',
icon: '📚',
},
{
title: 'Clean & Professional UI',
description: 'Minimal design focused on readability and smooth user experience.',
icon: '✨',
},
{
title: 'Fast & Reliable',
description: 'Built with modern technologies to ensure performance and scalability.',
icon: '⚡',
},
];


function Feature({ title, description, icon }) {
return (
<div className={clsx('col col--4', styles.card)}>
<div className={styles.icon}>{icon}</div>
<Heading as="h3" className={styles.cardTitle}>{title}</Heading>
<p className={styles.cardDesc}>{description}</p>
</div>
);
}


export default function HomepageFeatures(): ReactNode {
return (
<section className={styles.features}>
<div className="container">
<Heading as="h2" className={styles.sectionTitle}>Core Learning Areas</Heading>
<p className={styles.sectionSubtitle}>
Comprehensive resources covering AI, Robotics, and emerging technologies
</p>
<div className="row">
{FeatureList.map((item, idx) => (
<Feature key={idx} {...item} />
))}
</div>
</div>
</section>
);
}