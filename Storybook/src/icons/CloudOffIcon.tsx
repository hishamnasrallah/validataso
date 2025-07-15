import React from 'react';

interface CloudOffIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const CloudOffIcon = ({ color = "black", ...props }: CloudOffIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M2.33337 2.33397L4.85784 4.85843M13.6667 13.6673L12.5382 12.5388M4.85784 4.85843C4.44855 5.37722 4.165 5.99981 4.05314 6.68024C2.52765 6.8215 1.33331 8.1049 1.33331 9.6673C1.33331 11.3242 2.67646 12.6673 4.33331 12.6673C6.89551 12.6673 8.74011 12.6673 11.6666 12.6673C11.9698 12.6673 12.2624 12.6224 12.5382 12.5388M4.85784 4.85843L12.5382 12.5388M7.38098 3.38157C7.58272 3.35023 7.78945 3.33397 7.99998 3.33397C9.98651 3.33397 11.6348 4.78206 11.9468 6.68024C13.4723 6.8215 14.6666 8.1049 14.6666 9.6673C14.6666 9.97037 14.6217 10.2629 14.5381 10.5387" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 