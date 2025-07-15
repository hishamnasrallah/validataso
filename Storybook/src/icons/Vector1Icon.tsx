import React from 'react';

interface Vector1IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector1Icon = ({ color = "black", ...props }: Vector1IconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8.00001 5.33397V8.00064M8.00001 10.6673H8.00668M5.24001 1.33397H10.76L14.6667 5.24064V10.7606L10.76 14.6673H5.24001L1.33334 10.7606V5.24064L5.24001 1.33397Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 