import React from 'react';

interface CloseIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const CloseIcon = ({ color = "black", ...props }: CloseIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M12 4.00064L4 12.0006M4 4.00064L12 12.0006" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 