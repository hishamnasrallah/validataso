import React from 'react';

interface LogoutIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const LogoutIcon = ({ color = "black", ...props }: LogoutIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M5.33333 14.0006H10.6667C11.7868 14.0006 12.3468 14.0006 12.7747 13.7826C13.151 13.5909 13.457 13.285 13.6487 12.9086C13.8667 12.4808 13.8667 11.9208 13.8667 10.8006V5.20064C13.8667 4.08053 13.8667 3.52048 13.6487 3.09266C13.457 2.71633 13.151 2.41037 12.7747 2.21863C12.3468 2.00064 11.7868 2.00064 10.6667 2.00064H5.33333M8 8.00064H2.66666M2.66666 8.00064L4.66666 10.0006M2.66666 8.00064L4.66666 6.00064" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 