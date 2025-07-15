import React from 'react';

export const WarningOutlineIcon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9217_87971)">
            <path d="M8.00001 5.33334V8M8.00001 10.6667H8.00668M14.6667 8C14.6667 11.6819 11.6819 14.6667 8.00001 14.6667C4.31811 14.6667 1.33334 11.6819 1.33334 8C1.33334 4.3181 4.31811 1.33334 8.00001 1.33334C11.6819 1.33334 14.6667 4.3181 14.6667 8Z" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_9217_87971">
                <rect width="16" height="16" fill="white"/>
            </clipPath>
        </defs>
    </svg>
); 