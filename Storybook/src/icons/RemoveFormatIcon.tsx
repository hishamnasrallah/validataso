import React from 'react';

interface RemoveFormatIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const RemoveFormatIcon = ({ color = "black", ...props }: RemoveFormatIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M2.66667 4.66731V4.00064C2.66667 3.63983 2.80998 3.31249 3.04279 3.07245M6 13.334H10M8 8.00064V13.334M2 2.00064L14 14.0006M6.33333 2.66731H11.3333C11.9546 2.66731 12.2652 2.66731 12.5103 2.7688C12.8369 2.90413 13.0965 3.16369 13.2319 3.49039C13.3333 3.73543 13.3333 4.04605 13.3333 4.66731M8 2.66731V4.33397" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);