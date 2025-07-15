import React from 'react';

export const AcceptIcon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <circle cx="8" cy="8" r="7" fill={color}/>
        <path d="M10.4792 5.52083L7.50418 10.4792L5.52084 8.49583" stroke="white" stroke-width="1.16667" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 