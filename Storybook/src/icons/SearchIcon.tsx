import React from 'react';

interface SearchIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const SearchIcon = ({ color = "black", ...props }: SearchIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M11.3333 11.334L14 14M13.3333 7.33398C13.3333 10.6481 10.6482 13.3333 7.33333 13.3333C4.01851 13.3333 1.33333 10.6481 1.33333 7.33398C1.33333 4.01915 4.01851 1.33398 7.33333 1.33398C10.6482 1.33398 13.3333 4.01915 13.3333 7.33398Z" stroke={color} stroke-width="1.33333" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
); 