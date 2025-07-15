import React from 'react';

interface Vector5IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector5Icon = ({ color = "black", ...props }: Vector5IconProps) => (
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M4.99976 1.00064H8.99976M0.999756 3.00064H12.9998M11.6664 3.00064L11.1989 10.0135C11.1288 11.0656 11.0937 11.5918 10.8664 11.9906C10.6664 12.3418 10.3646 12.6242 10.0009 12.8004C9.58776 13.0006 9.06049 13.0006 8.00596 13.0006H5.99356C4.93903 13.0006 4.41178 13.0006 3.99865 12.8004C3.63493 12.6242 3.33315 12.3418 3.13308 11.9906C2.90583 11.5918 2.87076 11.0656 2.80062 10.0135L2.33309 3.00064M5.66642 6.00064V9.33397M8.33309 6.00064V9.33397" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 