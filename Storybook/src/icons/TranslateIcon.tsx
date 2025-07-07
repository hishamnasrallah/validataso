import React from 'react';

interface IconProps extends React.SVGProps<SVGSVGElement> {
  width?: number;
  height?: number;
  color?: string;
}

export const TranslateIcon: React.FC<IconProps> = ({ width = 16, height = 14, color = "black", ...props }) => (
  <svg width={width} height={height} viewBox="0 0 16 14" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M8.60865 10.334H13.3913M8.60865 10.334L7.33331 13.0006M8.60865 10.334L10.5188 6.33997C10.6728 6.01817 10.7497 5.85724 10.855 5.80637C10.9466 5.76217 11.0534 5.76217 11.1449 5.80637C11.2502 5.85724 11.3272 6.01817 11.4811 6.33997L13.3913 10.334M13.3913 10.334L14.6666 13.0006M1.33331 2.33397H5.33331M5.33331 2.33397H7.66665M5.33331 2.33397V1.00064M7.66665 2.33397H9.33331M7.66665 2.33397C7.33591 4.3055 6.56837 6.09144 5.44368 7.59024M5.44368 7.59024C5.84175 7.89537 6.25829 8.15051 6.66665 8.33397M5.44368 7.59024C4.54199 6.89917 3.73515 5.95171 3.33331 5.00064M5.44368 7.59024C4.37389 9.01591 2.98093 10.1818 1.33331 11.0006" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 