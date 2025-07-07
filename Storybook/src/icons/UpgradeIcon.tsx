import React from 'react';

interface UpgradeIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const UpgradeIcon = ({ color = "black", ...props }: UpgradeIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_5344_105512)">
            <path d="M4.66668 13.7754C2.674 12.6227 1.33334 10.4682 1.33334 8.00065C1.33334 4.31874 4.31811 1.33397 8.00001 1.33397C11.6819 1.33397 14.6667 4.31874 14.6667 8.00065C14.6667 10.4682 13.326 12.6227 11.3333 13.7754M10.6667 8.00065L8.00001 5.33402M8.00001 5.33402L5.33334 8.00065M8.00001 5.33402V14.6673" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_5344_105512">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 