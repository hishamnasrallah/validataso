import React from 'react';

interface TimeRefreshIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const TimeRefreshIcon = ({ color = "black", ...props }: TimeRefreshIconProps) => (
  <svg viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
    <path d="M15.1333 7.66731L13.8003 9.00064L12.4667 7.66731M13.9634 8.66731C13.9876 8.44844 14 8.22597 14 8.00064C14 4.68693 11.3137 2.00064 8 2.00064C4.68629 2.00064 2 4.68693 2 8.00064C2 11.3144 4.68629 14.0006 8 14.0006C9.88487 14.0006 11.5667 13.1315 12.6667 11.7722M8 4.66731V8.00064L10 9.33397" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
  </svg>
); 