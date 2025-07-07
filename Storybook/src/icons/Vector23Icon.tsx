import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const Vector23Icon: React.FC<IconProps> = ({ width = 14, height = 14, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 14 14" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M9.66667 4.33397L13 1.00064M13 1.00064H9.66667M13 1.00064V4.33397M4.33333 4.33397L1 1.00064M1 1.00064V4.33397M1 1.00064H4.33333M4.33333 9.66731L1 13.0006M1 13.0006H4.33333M1 13.0006V9.66731M9.66667 9.66731L13 13.0006M13 13.0006V9.66731M13 13.0006H9.66667" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 