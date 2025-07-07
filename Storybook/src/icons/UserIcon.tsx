import React from 'react';

interface UserIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const UserIcon = ({ color = "black", ...props }: UserIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M13.3333 14.0006C13.3333 13.0702 13.3333 12.6051 13.2185 12.2266C12.96 11.3743 12.293 10.7073 11.4407 10.4488C11.0622 10.334 10.5971 10.334 9.66667 10.334H6.33334C5.40297 10.334 4.93777 10.334 4.55925 10.4488C3.70697 10.7073 3.04003 11.3743 2.7815 12.2266C2.66667 12.6051 2.66667 13.0702 2.66667 14.0006M11 5.00064C11 6.65749 9.65687 8.00064 8.00001 8.00064C6.34315 8.00064 5.00001 6.65749 5.00001 5.00064C5.00001 3.34379 6.34315 2.00064 8.00001 2.00064C9.65687 2.00064 11 3.34379 11 5.00064Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 