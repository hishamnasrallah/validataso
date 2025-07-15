import React from 'react';

interface Vector26IconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const Vector26Icon = ({ color = "black", ...props }: Vector26IconProps) => (
  <svg viewBox="0 0 14 13" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M6.99998 12.334H13M1 12.334H2.11636C2.44249 12.334 2.60555 12.334 2.75899 12.2971C2.89504 12.2644 3.0251 12.2106 3.1444 12.1375C3.27895 12.055 3.39425 11.9397 3.62486 11.7091L12 3.33395C12.5523 2.78167 12.5523 1.88624 12 1.33395C11.4477 0.781669 10.5523 0.781669 10 1.33395L1.62484 9.7091C1.39424 9.9397 1.27893 10.055 1.19648 10.1896C1.12337 10.3089 1.0695 10.4389 1.03684 10.575C1 10.7284 1 10.8915 1 11.2176V12.334Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 