import React from 'react';

interface ItalicIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ItalicIcon = ({ color = "black", ...props }: ItalicIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M13.25 2.00064H6.5M9.5 14.0006H2.75M10.25 2.00064L5.75 14.0006" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);