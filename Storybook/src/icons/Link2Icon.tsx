import React from 'react';

interface Link2IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Link2Icon = ({ color = "black", ...props }: Link2IconProps) => (
  <svg viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
    <path d="M4 12.0006L12 4.00064M12 4.00064V10.0006M12 4.00064H6" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
); 