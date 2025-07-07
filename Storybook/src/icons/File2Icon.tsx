import React from 'react';

interface File2IconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const File2Icon = ({ color = "black", ...props }: File2IconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_1392_23286)">
            <path d="M9.33332 1.51366V4.26736C9.33332 4.64072 9.33332 4.82741 9.40599 4.97002C9.46992 5.09546 9.57186 5.19744 9.69732 5.26136C9.83992 5.33402 10.0266 5.33402 10.4 5.33402H13.1537M10.6667 8.66731H5.33332M10.6667 11.334H5.33332M6.66666 6.00064H5.33332M9.33332 1.33398H5.86666C4.74655 1.33398 4.1865 1.33398 3.75868 1.55196C3.38235 1.74371 3.07639 2.04967 2.88464 2.426C2.66666 2.85382 2.66666 3.41387 2.66666 4.53398V11.4673C2.66666 12.5874 2.66666 13.1474 2.88464 13.5753C3.07639 13.9516 3.38235 14.2576 3.75868 14.4493C4.1865 14.6673 4.74655 14.6673 5.86666 14.6673H10.1333C11.2535 14.6673 11.8135 14.6673 12.2413 14.4493C12.6177 14.2576 12.9236 13.9516 13.1153 13.5753C13.3333 13.1474 13.3333 12.5874 13.3333 11.4673V5.33398L9.33332 1.33398Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_1392_23286">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 