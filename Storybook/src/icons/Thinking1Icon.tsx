import React from 'react';

export const Thinking1Icon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9177_159337)">
            <path d="M2.78261 8.17403L8.93226 1.335L7.99999 6.88917H12.6105C13.0788 6.88917 13.3129 6.88917 13.4388 6.96633C13.5483 7.0335 13.6147 7.13584 13.6198 7.24574C13.6257 7.37186 13.4897 7.52306 13.2178 7.82547L13.2174 7.82597L7.06771 14.665L7.99999 9.11083H3.38952C2.92115 9.11083 2.68706 9.11083 2.5612 9.03367C2.45166 8.9665 2.38532 8.86415 2.38019 8.75425C2.3743 8.62811 2.51028 8.47689 2.78229 8.17439L2.78261 8.17403Z" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_9177_159337">
                <rect width="16" height="16" fill="white"/>
            </clipPath>
        </defs>
    </svg>
); 