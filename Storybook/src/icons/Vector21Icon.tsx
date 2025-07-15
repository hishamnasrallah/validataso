import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const Vector21Icon: React.FC<IconProps> = ({ width = 14, height = 12, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 14 12" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M1 3.33398H9M9 3.33398C9 4.43856 9.8954 5.33398 11 5.33398C12.1046 5.33398 13 4.43855 13 3.33398C13 2.22942 12.1046 1.33398 11 1.33398C9.8954 1.33398 9 2.22942 9 3.33398ZM5 8.66732H13M5 8.66732C5 9.77192 4.10457 10.6673 3 10.6673C1.89543 10.6673 1 9.77192 1 8.66732C1 7.56272 1.89543 6.66732 3 6.66732C4.10457 6.66732 5 7.56272 5 8.66732Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 