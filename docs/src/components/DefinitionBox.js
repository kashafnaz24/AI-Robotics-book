import React from 'react';
import clsx from 'clsx';

import styles from './DefinitionBox.module.css';

export default function DefinitionBox({ children, type = 'definition', title }) {
  const definitionClasses = clsx(
    styles.definitionBox,
    styles[type]
  );

  return (
    <div className={definitionClasses}>
      <div className={styles.header}>
        <h4 className={styles.title}>{title || type.charAt(0).toUpperCase() + type.slice(1)}</h4>
      </div>
      <div className={styles.content}>
        {children}
      </div>
    </div>
  );
}