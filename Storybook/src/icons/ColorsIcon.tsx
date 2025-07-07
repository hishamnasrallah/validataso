import React from 'react';

interface ColorsIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ColorsIcon = ({ color = "black", ...props }: ColorsIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_3321_99375)">
            <path d="M7.99992 13.6494C8.70758 14.2828 9.64212 14.668 10.6666 14.668C12.8757 14.668 14.6666 12.8771 14.6666 10.668C14.6666 8.82336 13.418 7.27036 11.7198 6.80809M4.28004 6.80809C2.58187 7.27036 1.33325 8.82336 1.33325 10.668C1.33325 12.8771 3.12411 14.668 5.33325 14.668C7.54238 14.668 9.33325 12.8771 9.33325 10.668C9.33325 10.1476 9.23392 9.65049 9.05312 9.19449M11.9999 5.33463C11.9999 7.54376 10.2091 9.33462 7.99992 9.33462C5.79078 9.33462 3.99992 7.54376 3.99992 5.33463C3.99992 3.12549 5.79078 1.33463 7.99992 1.33463C10.2091 1.33463 11.9999 3.12549 11.9999 5.33463Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_3321_99375">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 