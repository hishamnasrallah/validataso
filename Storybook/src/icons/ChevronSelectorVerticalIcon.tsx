import React from 'react';

interface ChevronSelectorVerticalIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ChevronSelectorVerticalIcon = ({ color = "black", ...props }: ChevronSelectorVerticalIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M4.66669 10.0006L8.00002 13.334L11.3334 10.0006M4.66669 6.00064L8.00002 2.6673L11.3334 6.00064" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 