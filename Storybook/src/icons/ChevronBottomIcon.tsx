import React from 'react';

interface ChevronBottomIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ChevronBottomIcon = ({ color = "black", ...props }: ChevronBottomIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M12 6L8.00003 10L4.00003 6" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 