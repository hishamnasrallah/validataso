import React from 'react';

interface CloudIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const CloudIcon = ({ color = "black", ...props }: CloudIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M4.33331 12.6673C2.67646 12.6673 1.33331 11.3242 1.33331 9.6673C1.33331 8.1049 2.52765 6.8215 4.05314 6.68024C4.36519 4.78206 6.01347 3.33397 7.99998 3.33397C9.98651 3.33397 11.6348 4.78206 11.9468 6.68024C13.4723 6.8215 14.6666 8.1049 14.6666 9.6673C14.6666 11.3242 13.3235 12.6673 11.6666 12.6673C8.74011 12.6673 6.89551 12.6673 4.33331 12.6673Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 