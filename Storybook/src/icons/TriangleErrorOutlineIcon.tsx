import React from 'react';

export const TriangleErrorOutlineIcon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M7.05563 2.81231L1.44596 12.5017C1.13481 13.0391 0.979235 13.3078 1.00223 13.5284C1.02229 13.7208 1.12307 13.8956 1.2795 14.0093C1.45884 14.1397 1.76935 14.1397 2.39036 14.1397H13.6096C14.2307 14.1397 14.5412 14.1397 14.7205 14.0093C14.8769 13.8956 14.9777 13.7208 14.9978 13.5284C15.0208 13.3078 14.8652 13.0391 14.554 12.5017L8.94438 2.81231C8.6344 2.27679 8.47937 2.00904 8.27715 1.91911C8.10071 1.84067 7.8993 1.84067 7.72293 1.91911C7.52064 2.00904 7.36561 2.2768 7.05563 2.81231Z" stroke={color} strokeWidth="1.33" strokeLinecap="round" strokeLinejoin="round"/>
        <path d="M8 6V8.66667M8 11.3333H8.00667" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
    </svg>
); 