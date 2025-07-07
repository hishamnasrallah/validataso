import React from 'react';

interface Vector9IconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const Vector9Icon = ({ color = "black", ...props }: Vector9IconProps) => (
    <svg width="12" height="14" viewBox="0 0 12 14" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M1.33301 2.32828C1.33301 1.68084 1.33301 1.35712 1.468 1.17868C1.5856 1.02322 1.76535 0.927016 1.95994 0.915396C2.1833 0.902056 2.45265 1.08163 2.99135 1.44076L10.0017 6.11434C10.4469 6.41108 10.6694 6.55948 10.7469 6.74648C10.8148 6.91001 10.8148 7.09374 10.7469 7.25728C10.6694 7.44428 10.4469 7.59261 10.0017 7.88941L2.99135 12.5629C2.45265 12.9221 2.1833 13.1017 1.95994 13.0883C1.76535 13.0767 1.5856 12.9805 1.468 12.8251C1.33301 12.6466 1.33301 12.3229 1.33301 11.6755V2.32828Z" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 