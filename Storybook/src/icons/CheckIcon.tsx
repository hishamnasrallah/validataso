import React from 'react';

interface CheckIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const CheckIcon = ({ color = "black", ...props }: CheckIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M11.8334 4.33334L6.50002 11.6667L4.16669 8.33334" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 