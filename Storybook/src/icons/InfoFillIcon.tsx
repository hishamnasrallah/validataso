import React from 'react';

interface InfoFillIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const InfoFillIcon = ({ color = "black", ...props }: InfoFillIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M14.6667 8.00065C14.6667 11.6825 11.6819 14.6673 8 14.6673C4.3181 14.6673 1.33334 11.6825 1.33334 8.00065C1.33334 4.31875 4.3181 1.33398 8 1.33398C11.6819 1.33398 14.6667 4.31875 14.6667 8.00065Z" fill={color} stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M8.00001 11.334V8.00065" stroke="white" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M8.00001 6.00065H8.00668" stroke="white" stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 