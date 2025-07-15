import React from 'react';

interface ChevronTopIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ChevronTopIcon = ({ color = "black", ...props }: ChevronTopIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M12 10L8 6L4 10" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 