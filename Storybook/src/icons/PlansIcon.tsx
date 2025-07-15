import React from 'react';

interface PlansIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const PlansIcon = ({ color = "black", ...props }: PlansIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M13.3333 7.33333V6C13.3333 3.65101 11.4157 1.66666 9.06666 1.66666H6.93333C4.58434 1.66666 2.66666 3.65101 2.66666 6V7.33333M2.66666 7.33333H13.3333V12.6667C13.3333 13.5932 12.5837 14.3333 11.6667 14.3333H4.33333C3.41634 14.3333 2.66666 13.5932 2.66666 12.6667V7.33333Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M8 10.6667V8" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 