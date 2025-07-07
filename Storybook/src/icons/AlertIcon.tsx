import React from 'react';

interface AlertIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const AlertIcon = ({ color = "black", ...props }: AlertIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M10.1848 13.7526C10.1848 13.7526 9.3484 14.5006 7.99946 14.5006C6.65052 14.5006 5.81412 13.7526 5.81412 13.7526M4.72144 2.8903C5.71854 1.87985 6.78417 1.50064 7.99946 1.50064C9.21474 1.50064 10.2804 1.87985 11.2775 2.8903C12.5581 4.18803 12.3701 5.24072 12.3701 7.48476C12.3701 9.72881 13.827 9.72881 13.827 10.4768C13.827 11.2248 13.0986 11.2248 13.0986 11.2248H7.99946H2.90032C2.90032 11.2248 2.17188 11.2248 2.17188 10.4768C2.17188 9.72881 3.62877 9.72881 3.62877 7.48476C3.62877 5.17537 3.44085 4.18803 4.72144 2.8903Z" stroke={color} stroke-width="1.33" stroke-linecap="round"/>
    </svg>
); 