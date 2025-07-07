import React from 'react';

interface Vector2IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector2Icon = ({ color = "black", ...props }: Vector2IconProps) => (
    <svg width="10" height="16" viewBox="0 0 10 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M5 1.33397V14.6673M8.33333 3.33397H3.33333C2.7145 3.33397 2.121 3.5798 1.68342 4.01739C1.24583 4.45497 1 5.04846 1 5.6673C1 6.28614 1.24583 6.87963 1.68342 7.31722C2.121 7.7548 2.7145 8.00064 3.33333 8.00064H6.66667C7.28551 8.00064 7.879 8.24647 8.31658 8.68405C8.75417 9.12164 9 9.71513 9 10.334C9 10.9528 8.75417 11.5463 8.31658 11.9839C7.879 12.4215 7.28551 12.6673 6.66667 12.6673H1" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 