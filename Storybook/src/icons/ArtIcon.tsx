import React from 'react';

interface ArtIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const ArtIcon = ({ color = "black", ...props }: ArtIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_9409_196617)">
            <path d="M5.99999 7.48289L8.51854 10.0014M5.31658 13.9846C4.40535 14.8959 2.66668 14.6681 1.33334 14.6681C2.01674 13.3348 1.10552 11.596 2.01674 10.6848C2.92797 9.77362 4.40535 9.77362 5.31658 10.6848C6.2278 11.596 6.2278 13.0734 5.31658 13.9846ZM7.94774 10.6178L14.0391 4.0391C14.5757 3.45966 14.5583 2.5598 13.9999 2.00141C13.4416 1.44301 12.5417 1.42571 11.9623 1.96223L5.38357 8.05363C5.04361 8.36843 4.87363 8.52583 4.7745 8.69363C4.53677 9.09616 4.5272 9.59376 4.74928 10.0051C4.8419 10.1767 5.0057 10.3405 5.33331 10.6681C5.66092 10.9957 5.82472 11.1595 5.99626 11.2521C6.40761 11.4742 6.90521 11.4646 7.30774 11.2269C7.47561 11.1278 7.63294 10.9578 7.94774 10.6178Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_9409_196617">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
);