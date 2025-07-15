import React from 'react';

interface WorldIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const WorldIcon = ({ color = "black", ...props }: WorldIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9187_206961)">
            <path d="M1.33334 8.00064H14.6667M1.33334 8.00064C1.33334 11.6825 4.31811 14.6673 8.00001 14.6673M1.33334 8.00064C1.33334 4.31874 4.31811 1.33397 8.00001 1.33397M14.6667 8.00064C14.6667 11.6825 11.6819 14.6673 8.00001 14.6673M14.6667 8.00064C14.6667 4.31874 11.6819 1.33397 8.00001 1.33397M8.00001 14.6673C9.66754 12.8417 10.6152 10.4726 10.6667 8.00064C10.6152 5.52866 9.66754 3.15954 8.00001 1.33397M8.00001 14.6673C6.33249 12.8417 5.38484 10.4726 5.33334 8.00064C5.38484 5.52866 6.33249 3.15954 8.00001 1.33397" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_9187_206961">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 