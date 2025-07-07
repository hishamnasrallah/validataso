import React from 'react';

interface LinkIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const LinkIcon = ({ color = "black", ...props }: LinkIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8.47172 12.2436L7.52885 13.1864C6.22713 14.4882 4.11659 14.4882 2.81484 13.1864C1.51309 11.8846 1.51309 9.7741 2.81484 8.47237L3.75765 7.52957M12.2429 8.47237L13.1857 7.52957C14.4875 6.2278 14.4875 4.11724 13.1857 2.8155C11.884 1.51375 9.77345 1.51375 8.47172 2.8155L7.52885 3.7583M5.66696 10.3342L10.3337 5.6676" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 