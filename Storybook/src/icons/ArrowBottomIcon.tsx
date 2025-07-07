import React from 'react';

interface ArrowBottomIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ArrowBottomIcon = ({ color = "black", ...props }: ArrowBottomIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8.00003 2.66666L8.00003 13.3333M8.00003 13.3333L4.00003 9.33333M8.00003 13.3333L12 9.33333" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 