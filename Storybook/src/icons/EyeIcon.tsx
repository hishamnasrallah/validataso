import React from 'react';

interface EyeIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const EyeIcon = ({ color = "black", ...props }: EyeIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9151_357752)">
            <path d="M1.61345 8.47547C1.52266 8.33167 1.47726 8.2598 1.45185 8.14894C1.43276 8.06567 1.43276 7.93434 1.45185 7.85107C1.47726 7.7402 1.52266 7.66834 1.61345 7.52454C2.36372 6.33656 4.59697 3.33334 8.0003 3.33334C11.4036 3.33334 13.6369 6.33656 14.3872 7.52454C14.478 7.66834 14.5234 7.7402 14.5488 7.85107C14.5678 7.93434 14.5678 8.06567 14.5488 8.14894C14.5234 8.2598 14.478 8.33167 14.3872 8.47547C13.6369 9.66347 11.4036 12.6667 8.0003 12.6667C4.59697 12.6667 2.36372 9.66347 1.61345 8.47547Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M8.00003 10C9.10463 10 10 9.1046 10 8C10 6.8954 9.10463 6 8.00003 6C6.89543 6 6.00003 6.8954 6.00003 8C6.00003 9.1046 6.89543 10 8.00003 10Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_9151_357752">
                <rect width="16" height="16" fill="white"/>
            </clipPath>
        </defs>
    </svg>
); 