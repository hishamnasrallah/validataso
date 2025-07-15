import React from 'react';

interface Check2IconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const Check2Icon = ({ color = "black", ...props }: Check2IconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_1474_49280)">
            <path d="M10.6136 5.50064L6.97725 10.5006L5.38634 8.22792M14.6667 8.00064C14.6667 11.6825 11.6819 14.6673 8 14.6673C4.31809 14.6673 1.33333 11.6825 1.33333 8.00064C1.33333 4.31874 4.31809 1.33398 8 1.33398C11.6819 1.33398 14.6667 4.31874 14.6667 8.00064Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_1474_49280">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 