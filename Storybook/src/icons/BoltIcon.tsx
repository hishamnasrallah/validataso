import React from 'react';

interface BoltIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const BoltIcon = ({ color = "black", ...props }: BoltIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M3.125 8.00064H9.125C10.7818 8.00064 12.125 6.65747 12.125 5.00064C12.125 3.34379 10.7818 2.00064 9.125 2.00064H3.125V8.00064ZM3.125 8.00064H9.875C11.5318 8.00064 12.875 9.34382 12.875 11.0006C12.875 12.6575 11.5318 14.0006 9.875 14.0006H3.125V8.00064Z" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);