import React from 'react';

interface RefreshIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const RefreshIcon = ({ color = "black", ...props }: RefreshIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M13.6353 8.59597C13.4501 10.3359 12.4643 11.9664 10.8329 12.9082C8.12259 14.473 4.65692 13.5444 3.09211 10.8341L2.92545 10.5454M2.36408 7.40531C2.54928 5.66538 3.53514 4.03489 5.16647 3.09305C7.87679 1.52825 11.3425 2.45687 12.9073 5.16719L13.0739 5.45587M2.32877 12.0447L2.8168 10.2233L4.63817 10.7114M11.3616 5.28998L13.1829 5.77801L13.671 3.95665" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 