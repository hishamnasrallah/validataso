import React from 'react';

interface ResizeInputIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const ResizeInputIcon = ({ color = "black", ...props }: ResizeInputIconProps) => (
  <svg viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
    <path d="M10 12.6673L12.6667 10.0006M5.66669 12.6673L12.6667 5.66731" stroke={color} stroke-width="1.33" stroke-linecap="round"/>
  </svg>
); 