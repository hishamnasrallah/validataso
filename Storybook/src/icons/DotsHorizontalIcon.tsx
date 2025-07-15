import React from 'react';

interface DotsHorizontalIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const DotsHorizontalIcon = ({ color = "black", ...props }: DotsHorizontalIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8.00016 8.66729C8.36836 8.66729 8.66683 8.36882 8.66683 8.00062C8.66683 7.63242 8.36836 7.33395 8.00016 7.33395C7.63196 7.33395 7.3335 7.63242 7.3335 8.00062C7.3335 8.36882 7.63196 8.66729 8.00016 8.66729Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M12.6667 8.66729C13.0349 8.66729 13.3333 8.36882 13.3333 8.00062C13.3333 7.63242 13.0349 7.33395 12.6667 7.33395C12.2985 7.33395 12 7.63242 12 8.00062C12 8.36882 12.2985 8.66729 12.6667 8.66729Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M3.33317 8.66729C3.70136 8.66729 3.99984 8.36881 3.99984 8.00062C3.99984 7.63243 3.70136 7.33395 3.33317 7.33395C2.96498 7.33395 2.6665 7.63242 2.6665 8.00062C2.6665 8.36882 2.96498 8.66729 3.33317 8.66729Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 