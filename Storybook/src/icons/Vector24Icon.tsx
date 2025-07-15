import React from 'react';

interface Vector24IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector24Icon = ({ color = "black", ...props }: Vector24IconProps) => (
  <svg viewBox="0 0 12 10" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M1.20001 9.00064L5.20001 5.00064L1.20001 1.00064M6.80001 9.00064L10.8 5.00064L6.80001 1.00064" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 