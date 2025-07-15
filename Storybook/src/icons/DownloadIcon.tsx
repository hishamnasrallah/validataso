import React from 'react';

interface DownloadIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const DownloadIcon = ({ color = "black", ...props }: DownloadIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M14 10.0006V10.8006C14 11.9208 14 12.4808 13.782 12.9086C13.5903 13.285 13.2843 13.5909 12.908 13.7826C12.4801 14.0006 11.9201 14.0006 10.8 14.0006H5.2C4.07989 14.0006 3.51984 14.0006 3.09202 13.7826C2.71569 13.5909 2.40973 13.285 2.21799 12.9086C2 12.4808 2 11.9208 2 10.8006V10.0006M11.3333 6.66731L8 10.0006M8 10.0006L4.66667 6.66731M8 10.0006V2.00064" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 