import React from 'react';

interface InfoNeutralIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const InfoNeutralIcon = ({ color = "black", ...props }: InfoNeutralIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M8 15C4.134 15 1 11.866 1 8C1 4.134 4.134 1 8 1C11.866 1 15 4.134 15 8C15 11.866 11.866 15 8 15Z" fill={color}/>
        <path d="M7.29999 10.8V8C7.29999 7.6134 7.61339 7.3 7.99999 7.3C8.38659 7.3 8.69999 7.6134 8.69999 8V10.8C8.69999 11.1866 8.38659 11.5 7.99999 11.5C7.61339 11.5 7.29999 11.1866 7.29999 10.8Z" fill="white"/>
        <path d="M7.99999 4.5C8.38659 4.5 8.69999 4.8134 8.69999 5.2C8.69999 5.5866 8.38659 5.9 7.99999 5.9C7.61339 5.9 7.29999 5.5866 7.29999 5.2C7.29999 4.8134 7.61339 4.5 7.99999 4.5Z" fill="white"/>
    </svg>
); 