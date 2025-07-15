import React from 'react';

interface EnterReverseIconProps extends React.SVGProps<SVGSVGElement> {
    color?: string;
}

export const EnterReverseIcon = ({ color = "black", ...props }: EnterReverseIconProps) => (
  <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
<path d="M2.66602 2.66602V3.59935C2.66602 5.83956 2.66602 6.95968 3.10199 7.81528C3.48548 8.56795 4.0974 9.17988 4.85006 9.56335C5.7057 9.99935 6.82582 9.99935 9.06602 9.99935H13.3327M13.3327 9.99935L9.99935 6.66602M13.3327 9.99935L9.99935 13.3327" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
); 