import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const Vector20Icon: React.FC<IconProps> = ({ width = 14, height = 12, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 14 12" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M1 0.667297H9.66667M1 3.33396H7M1 6.00063H5M7.66667 6.00063L10.3333 3.33396M10.3333 3.33396L13 6.00063M10.3333 3.33396V11.334" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 