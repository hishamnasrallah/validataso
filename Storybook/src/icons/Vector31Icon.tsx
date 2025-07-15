import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const Vector31Icon: React.FC<IconProps> = ({ width = 14, height = 14, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M7 7.00064H13M7 1.00064V13.0006M4.2 1.00064H9.8C10.9201 1.00064 11.4801 1.00064 11.908 1.21863C12.2843 1.41037 12.5903 1.71633 12.782 2.09266C13 2.52048 13 3.08053 13 4.20064V9.80064C13 10.9208 13 11.4808 12.782 11.9086C12.5903 12.285 12.2843 12.5909 11.908 12.7826C11.4801 13.0006 10.9201 13.0006 9.8 13.0006H4.2C3.07989 13.0006 2.51984 13.0006 2.09202 12.7826C1.71569 12.5909 1.40973 12.285 1.21799 11.9086C1 11.4808 1 10.9208 1 9.80064V4.20064C1 3.08053 1 2.52048 1.21799 2.09266C1.40973 1.71633 1.71569 1.41037 2.09202 1.21863C2.51984 1.00064 3.07989 1.00064 4.2 1.00064Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 