import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const Vector28Icon: React.FC<IconProps> = ({ width = 14, height = 12, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 14 12" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M2.42856 10.5721L6.99999 6.00064L11.5714 1.42922M1.28571 2.57207H5.85713M5.85713 2.57207L4.14285 0.857788M5.85713 2.57207L4.14285 4.28636M12.7143 9.42922H8.14285M8.14285 9.42922L9.85713 7.71493M8.14285 9.42922L9.85713 11.1435" stroke={color} stroke-width="1.33" stroke-linecap="round"/>
</svg>
); 