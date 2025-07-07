import React from 'react';

interface ChevronLeftIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ChevronLeftIcon = ({ color = "black", ...props }: ChevronLeftIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M10 12L6 8L10 4" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 