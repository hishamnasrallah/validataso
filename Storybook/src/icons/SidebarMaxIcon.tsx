import React from 'react';

export const SidebarMaxIcon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_5358_2160)">
            <path d="M15 11.5V4.50001C15 3.1193 13.8807 2.00001 12.5 2.00001H3.5C2.11929 2.00001 1 3.1193 1 4.50001V11.5C1 12.8807 2.11929 14 3.5 14H12.5C13.8807 14 15 12.8807 15 11.5Z" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
            <path d="M3.50001 8H6.83334M6.83334 8L5.58334 6.75M6.83334 8L5.58334 9.25" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_5358_2160">
                <rect width="16" height="16" fill="white"/>
            </clipPath>
        </defs>
    </svg>
); 