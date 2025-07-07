import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const Vector22Icon: React.FC<IconProps> = ({ width = 14, height = 10, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 14 10" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M3 5.00064H11M1 1.00064H13M5 9.00064H9" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 