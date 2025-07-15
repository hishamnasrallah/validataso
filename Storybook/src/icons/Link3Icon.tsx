import React from 'react';

interface Link3IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Link3Icon = ({ color = "black", ...props }: Link3IconProps) => (
  <svg viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
    <path d="M10 2.00064H14M14 2.00064V6.00064M14 2.00064L6.66667 9.33397M12 8.66731V12.6673C12 13.0209 11.8595 13.3601 11.6095 13.6101C11.3594 13.8602 11.0203 14.0006 10.6667 14.0006H3.33333C2.97971 14.0006 2.64057 13.8602 2.39052 13.6101C2.14048 13.3601 2 13.0209 2 12.6673V5.33397C2 4.98035 2.14048 4.64121 2.39052 4.39117C2.64057 4.14112 2.97971 4.00064 3.33333 4.00064H7.33333" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
  </svg>
); 