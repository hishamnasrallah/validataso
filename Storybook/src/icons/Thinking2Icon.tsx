import React from 'react';

export const Thinking2Icon = ({ color = "black", ...props }: React.SVGProps<SVGSVGElement> & { color?: string }) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M6 11.6667H2.33333M4.33333 8H1.33333M6 4.33334H2.66666" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
        <path d="M6.93585 8.15667L11.3335 2L10.6668 7H13.9637C14.2987 7 14.4661 7 14.5561 7.06947C14.6344 7.12993 14.6819 7.22207 14.6855 7.321C14.6897 7.43454 14.5925 7.57065 14.398 7.84289L14.3977 7.84333L10.0001 14L10.6668 9H7.36985C7.03492 9 6.86752 9 6.77752 8.93053C6.69919 8.87007 6.65175 8.77793 6.64808 8.679C6.64387 8.56545 6.74111 8.42931 6.93562 8.15699L6.93585 8.15667Z" stroke={color} strokeWidth="1.33333" strokeLinecap="round" strokeLinejoin="round"/>
    </svg>
); 