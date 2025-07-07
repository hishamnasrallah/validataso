import React from 'react';

interface Vector4IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector4Icon = ({ color = "black", ...props }: Vector4IconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8.00001 4.00064V8.00064L10.6667 9.33397M14.6667 8.00064C14.6667 11.6825 11.6819 14.6673 8.00001 14.6673C4.31811 14.6673 1.33334 11.6825 1.33334 8.00064C1.33334 4.31874 4.31811 1.33397 8.00001 1.33397C11.6819 1.33397 14.6667 4.31874 14.6667 8.00064Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 