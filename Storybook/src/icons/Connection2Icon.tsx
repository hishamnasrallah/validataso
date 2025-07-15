import React from 'react';

interface Connection2IconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const Connection2Icon = ({ color = "black", ...props }: Connection2IconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M14 12.0006L12 10.0006M14 12.0006L12 14.0006M14 12.0006L6.75 12.0006C5.64543 12.0006 4.75 11.1052 4.75 10.0006V7.50064M4.75 7.50064L7.5 4.75064L4.75 2.00064L2 4.75064L4.75 7.50064Z" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);