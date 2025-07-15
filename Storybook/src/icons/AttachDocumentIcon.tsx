import React from 'react';

interface AttachDocumentIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const AttachDocumentIcon = ({ color = "black", ...props }: AttachDocumentIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <g clipPath="url(#clip0_3682_81150)">
            <path d="M13.3333 4.66731V4.53398C13.3333 3.41387 13.3333 2.85382 13.1153 2.426C12.9236 2.04967 12.6177 1.74371 12.2413 1.55196C11.8135 1.33398 11.2535 1.33398 10.1333 1.33398H5.86666C4.74655 1.33398 4.1865 1.33398 3.75868 1.55196C3.38235 1.74371 3.07639 2.04967 2.88464 2.426C2.66666 2.85382 2.66666 3.41387 2.66666 4.53398V11.4673C2.66666 12.5874 2.66666 13.1474 2.88464 13.5753C3.07639 13.9516 3.38235 14.2576 3.75868 14.4493C4.1865 14.6673 4.74655 14.6673 5.86666 14.6673H8.33332M8.33332 7.33398H5.33332M7.66666 10.0006H5.33332M10.6667 4.66731H5.33332M12 12.0006V8.33398C12 7.78171 12.4477 7.33398 13 7.33398C13.5523 7.78171 14 7.33398 14 8.33398V12.0006C14 13.1052 13.1046 14.0006 12 14.0006C10.8954 14.0006 9.99999 13.1052 9.99999 12.0006V9.33398" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        </g>
        <defs>
            <clipPath id="clip0_3682_81150">
                <rect width="16" height="16" fill="white" transform="translate(0 0.000640869)"/>
            </clipPath>
        </defs>
    </svg>
); 