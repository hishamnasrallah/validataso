import React from 'react';

interface Vector8IconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const Vector8Icon = ({ color = "black", ...props }: Vector8IconProps) => (
    <svg width="8" height="12" viewBox="0 0 8 12" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M5.49998 6.00088C5.49998 6.36908 5.79845 6.66755 6.16665 6.66755C6.53485 6.66755 6.83331 6.36908 6.83331 6.00088C6.83331 5.63268 6.53485 5.33421 6.16665 5.33421C5.79845 5.33421 5.49998 5.63268 5.49998 6.00088Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M5.49998 10.6674C5.49998 11.0356 5.79845 11.3341 6.16665 11.3341C6.53485 11.3341 6.83331 11.0356 6.83331 10.6674C6.83331 10.2992 6.53485 10.0007 6.16665 10.0007C5.79845 10.0007 5.49998 10.2992 5.49998 10.6674Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M5.49998 1.33389C5.49998 1.70207 5.79846 2.00055 6.16665 2.00055C6.53484 2.00055 6.83331 1.70207 6.83331 1.33389C6.83331 0.965701 6.53485 0.667221 6.16665 0.667221C5.79845 0.667221 5.49998 0.965701 5.49998 1.33389Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M1.16664 6.00088C1.16664 6.36908 1.4651 6.66755 1.8333 6.66755C2.2015 6.66755 2.49997 6.36908 2.49997 6.00088C2.49997 5.63268 2.2015 5.33421 1.8333 5.33421C1.4651 5.33421 1.16664 5.63268 1.16664 6.00088Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M1.16664 10.6674C1.16664 11.0356 1.4651 11.3341 1.8333 11.3341C2.2015 11.3341 2.49997 11.0356 2.49997 10.6674C2.49997 10.2992 2.2015 10.0007 1.8333 10.0007C1.4651 10.0007 1.16664 10.2992 1.16664 10.6674Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M1.16664 1.33389C1.16664 1.70207 1.46511 2.00055 1.8333 2.00055C2.20149 2.00055 2.49997 1.70207 2.49997 1.33389C2.49997 0.965701 2.2015 0.667221 1.8333 0.667221C1.4651 0.667221 1.16664 0.965701 1.16664 1.33389Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 