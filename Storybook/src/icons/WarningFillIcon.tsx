import React from 'react';

export const WarningFillIcon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M7.99997 1C4.13397 1 0.999969 4.13404 0.999969 8C0.999969 11.866 4.13397 15 7.99997 15C11.8659 15 15 11.866 15 8C15 4.13404 11.8659 1 7.99997 1Z" fill={color}/>
        <path d="M8 5.33333V8M8 10.6667H8.00667" stroke="white" strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
    </svg>
); 