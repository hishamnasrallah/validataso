import React from 'react';

interface StrikethroughIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const StrikethroughIcon = ({ color = "black", ...props }: StrikethroughIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M3.5 11.0006C3.5 12.6575 4.84314 14.0006 6.5 14.0006H9.5C11.1568 14.0006 12.5 12.6575 12.5 11.0006C12.5 9.34382 11.1568 8.00064 9.5 8.00064M12.5 5.00064C12.5 3.34379 11.1568 2.00064 9.5 2.00064H6.5C4.84314 2.00064 3.5 3.34379 3.5 5.00064M1.25 8.00064H14.75" stroke={color} stroke-width="1.33" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
);