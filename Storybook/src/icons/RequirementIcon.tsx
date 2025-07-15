import React from 'react';

interface RequirementIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const RequirementIcon = ({ color = "black", ...props }: RequirementIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8 2.50064V13.5006M12.125 3.87564L3.875 12.1256M13.5 8.00064H2.5M12.125 12.1256L3.875 3.87564" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);