import React from 'react';

interface DeclineIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const DeclineIcon = ({ color = "black", ...props }: DeclineIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <circle cx="8" cy="8" r="7" fill={color}/>
        <path d="M10.48 10.48L5.52004 5.52M5.52004 10.48L10.48 5.52" stroke="white" stroke-width="1.17" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 