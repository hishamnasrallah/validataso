import React from 'react';

interface DevIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const DevIcon = ({ color = "black", ...props }: DevIconProps) => (
  <svg viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
    <path d="M11.3333 11.334L14.6667 8.00064L11.3333 4.66731M4.66667 4.66731L1.33334 8.00064L4.66667 11.334M9.33334 2.00064L6.66667 14.0006" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
);
