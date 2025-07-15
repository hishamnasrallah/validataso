import React from 'react';

interface MistralIconProps extends React.SVGProps<SVGSVGElement> {
  color?: string;
}

export const MistralIcon = ({ color, ...props }: MistralIconProps) => (
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg" {...props}>
        <path d="M4.57045 2.33919H2.28516V4.60324H4.57045V2.33919Z" fill={color || "#FFD800"}/>
        <path d="M13.713 2.33919H11.4277V4.60324H13.713V2.33919Z" fill={color || "#FFD800"}/>
        <path d="M6.85575 4.60299H2.28516V6.86705H6.85575V4.60299Z" fill={color || "#FFAF00"}/>
        <path d="M13.7133 4.60299H9.1427V6.86705H13.7133V4.60299Z" fill={color || "#FFAF00"}/>
        <path d="M13.713 6.86678H2.28516V9.13072H13.713V6.86678Z" fill={color || "#FF8205"}/>
        <path d="M4.57045 9.13157H2.28516V11.3956H4.57045V9.13157Z" fill={color || "#FA500F"}/>
        <path d="M9.14211 9.13108H6.85681V11.3951H9.14211V9.13108Z" fill={color || "#FA500F"}/>
        <path d="M13.713 9.13108H11.4277V11.3951H13.713V9.13108Z" fill={color || "#FA500F"}/>
        <path d="M6.85726 11.3968H0V13.6609H6.85726V11.3968Z" fill={color || "#E10500"}/>
        <path d="M16 11.3968H9.1427V13.6609H16V11.3968Z" fill={color || "#E10500"}/>
    </svg>
); 