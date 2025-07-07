import React from 'react';

interface UnderlineIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const UnderlineIcon = ({ color = "black", ...props }: UnderlineIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M12.2353 2.00064V6.94182C12.2353 9.2809 10.3391 11.1771 7.99999 11.1771C5.66091 11.1771 3.7647 9.2809 3.7647 6.94182V2.00064M2.35294 14.0006H13.6471" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);