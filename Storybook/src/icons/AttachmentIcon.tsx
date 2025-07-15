import React from 'react';

interface AttachmentIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const AttachmentIcon = ({ color = "black", ...props }: AttachmentIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9162_325214)">
            <path d="M14.1015 7.26665L8.0911 13.277C6.72424 14.6438 4.50817 14.6438 3.14134 13.277C1.7745 11.9102 1.7745 9.69411 3.14134 8.32725L9.15177 2.31687C10.063 1.40565 11.5404 1.40565 12.4516 2.31687C13.3628 3.22809 13.3628 4.70548 12.4516 5.6167L6.6769 11.3914C6.22126 11.847 5.48256 11.847 5.02696 11.3914C4.57134 10.9358 4.57134 10.1971 5.02696 9.74151L10.0946 4.67389" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_9162_325214">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 