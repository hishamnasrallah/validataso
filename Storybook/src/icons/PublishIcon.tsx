import React from 'react';

interface PublishIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const PublishIcon = ({ color = "black", ...props }: PublishIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M2.66666 10.8288C1.86267 10.2906 1.33333 9.37411 1.33333 8.33397C1.33333 6.77157 2.52767 5.48817 4.05315 5.34689C4.3652 3.44873 6.01349 2.00064 7.99999 2.00064C9.98653 2.00064 11.6348 3.44873 11.9469 5.34689C13.4723 5.48817 14.6667 6.77157 14.6667 8.33397C14.6667 9.37411 14.1373 10.2906 13.3333 10.8288M5.33333 10.6673L7.99999 8.00064M7.99999 8.00064L10.6667 10.6673M7.99999 8.00064V14.0006" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 