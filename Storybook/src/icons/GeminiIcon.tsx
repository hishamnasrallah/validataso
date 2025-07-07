import React from 'react';

interface GeminiIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const GeminiIcon = ({ color, ...props }: GeminiIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9217_304755)">
            <path d="M7.9972 16C7.9972 14.8914 7.78585 13.8514 7.35743 12.88C6.94615 11.9086 6.37493 11.0571 5.65518 10.3371C4.93544 9.61714 4.09003 9.05143 3.11895 8.64C2.14787 8.21143 1.10824 8 6.10352e-05 8C1.10824 8 2.14787 7.79429 3.11895 7.37714C4.09003 6.94857 4.94115 6.37714 5.65518 5.65714C6.37493 4.93714 6.94044 4.09143 7.35743 3.12C7.78585 2.14857 7.9972 1.10857 7.9972 0C7.9972 1.10857 8.20285 2.14857 8.61984 3.12C9.04826 4.09143 9.61948 4.94286 10.3392 5.65714C11.059 6.37714 11.9044 6.94857 12.8812 7.37714C13.8523 7.78857 14.8919 8 16.0001 8C14.8919 8 13.8523 8.21143 12.8812 8.64C11.9101 9.05143 11.059 9.61714 10.3392 10.3371C9.61948 11.0571 9.04826 11.9029 8.61984 12.88C8.20856 13.8514 7.9972 14.8914 7.9972 16Z" fill={color || "url(#paint0_radial_9217_304755)"}/>
        </g>
        <defs>
            <radialGradient id="paint0_radial_9217_304755" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(-0.904925 4.77121) rotate(18.6862) scale(17.0231 136.418)">
                <stop offset="0.07" stopColor="#9168C0"/>
                <stop offset="0.34" stopColor="#5684D1"/>
                <stop offset="0.67" stopColor="#1BA1E3"/>
            </radialGradient>
            <clipPath id="clip0_9217_304755">
                <rect width="16" height="16" fill="white"/>
            </clipPath>
        </defs>
    </svg>
); 