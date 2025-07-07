import React from 'react';

interface EnterIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const EnterIcon = ({ color = "black", ...props }: EnterIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M4 8.90714H9.65622C10.7608 8.90714 11.6562 8.01171 11.6562 6.90714V5.00113M4 8.90714L6.90601 6.00113M4 8.90714L6.90601 11.8131" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 