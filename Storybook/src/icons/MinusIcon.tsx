import React from 'react';

interface MinusIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const MinusIcon = ({ color = "#fff", ...props }) => (
    <svg width="17" height="16" viewBox="0 0 17 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M5.83499 8H11.165" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
    </svg>
); 