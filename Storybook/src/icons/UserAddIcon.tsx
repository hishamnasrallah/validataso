import React from 'react';

interface UserAddIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const UserAddIcon = ({ color = "black", ...props }: UserAddIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M2.66667 14.0006C2.66667 13.0702 2.66667 12.6051 2.7815 12.2266C3.04003 11.3743 3.70697 10.7073 4.55925 10.4488C4.93777 10.334 5.40297 10.334 6.33334 10.334H8.00001M12.1954 9.72443V14.0006M10.0573 11.8625H14.3335M11 5.00064C11 6.65749 9.65687 8.00064 8.00001 8.00064C6.34315 8.00064 5.00001 6.65749 5.00001 5.00064C5.00001 3.34379 6.34315 2.00064 8.00001 2.00064C9.65687 2.00064 11 3.34379 11 5.00064Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 