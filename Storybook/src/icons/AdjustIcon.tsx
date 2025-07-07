import React from 'react';

interface AdjustIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const AdjustIcon = ({ color = "black", ...props }: AdjustIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M14 6.6673H8.66667M14 4.00063H8.66667M14 9.33396H8.66667M14 12.0006H8.66667M4 13.334V2.6673M4 13.334L2 11.334M4 13.334L6 11.334M4 2.6673L2 4.6673M4 2.6673L6 4.6673" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);