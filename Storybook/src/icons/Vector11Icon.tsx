import React from 'react';

interface Vector11IconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const Vector11Icon = ({ color = "black", ...props }: Vector11IconProps) => (
    <svg width="14" height="12" viewBox="0 0 14 12" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M1 0.667313H9.66667M1 3.33398H7M1 6.00065H7M10.3333 3.33398V11.334M10.3333 11.334L7.66667 8.66731M10.3333 11.334L13 8.66731" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 