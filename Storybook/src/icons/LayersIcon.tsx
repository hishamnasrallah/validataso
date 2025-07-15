import React from 'react';

interface LayersIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const LayersIcon = ({ color = "black", ...props }: LayersIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_3321_99374)">
            <path d="M1.33325 8.00103L7.76139 11.2151C7.84885 11.2588 7.89258 11.2807 7.93845 11.2893C7.97905 11.2969 8.02079 11.2969 8.06139 11.2893C8.10725 11.2807 8.15098 11.2588 8.23845 11.2151L14.6666 8.00103M1.33325 11.3344L7.76139 14.5484C7.84885 14.5922 7.89258 14.614 7.93845 14.6226C7.97905 14.6302 8.02079 14.6302 8.06139 14.6226C8.10725 14.614 8.15098 14.5922 8.23845 14.5484L14.6666 11.3344M1.33325 4.66767L7.76139 1.4536C7.84885 1.40987 7.89258 1.38801 7.93845 1.37941C7.97905 1.37178 8.02079 1.37178 8.06139 1.37941C8.10725 1.38801 8.15098 1.40987 8.23845 1.4536L14.6666 4.66767L8.23845 7.88177C8.15098 7.9255 8.10725 7.94737 8.06139 7.95597C8.02079 7.96357 7.97905 7.96357 7.93845 7.95597C7.89258 7.94737 7.84885 7.9255 7.76139 7.88177L1.33325 4.66767Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_3321_99374">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 