import React from 'react';

interface HelpIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const HelpIcon = ({ color = "black", ...props }: HelpIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_5620_265928)">
            <path d="M6.05998 6.00064C6.21671 5.55509 6.52608 5.17938 6.93331 4.94006C7.34051 4.70075 7.81925 4.61327 8.28478 4.69312C8.75031 4.77297 9.17251 5.01499 9.47671 5.37633C9.78085 5.73766 9.94738 6.19499 9.94665 6.66731C9.94665 8.00064 7.94665 8.66731 7.94665 8.66731M7.99998 11.334H8.00665M14.6666 8.00064C14.6666 11.6825 11.6818 14.6673 7.99998 14.6673C4.31808 14.6673 1.33331 11.6825 1.33331 8.00064C1.33331 4.31874 4.31808 1.33398 7.99998 1.33398C11.6818 1.33398 14.6666 4.31874 14.6666 8.00064Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_5620_265928">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 