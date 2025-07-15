import React from 'react';

interface Vector25IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector25Icon = ({ color = "black", ...props }: Vector25IconProps) => (
  <svg viewBox="0 0 12 10" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M10.8 9.00064L6.79998 5.00064L10.8 1.00064M5.19998 9.00064L1.19998 5.00064L5.19998 1.00064" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 