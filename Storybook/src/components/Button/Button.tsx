import React from "react";
import './button.scss';

export type Size = 'xs' | 's' | 'sm' | 'md' | 'xl';
export type Variant =
  | 'primary-glow'
  | 'primary'
  | 'primary-blue'
  | 'secondary-blue'
  | 'secondary-outline'
  | 'secondary-gray'
  | 'tertiary'
  | 'tertiary-outline'
  | 'tertiary-blue'
  | 'link-gray'
  | 'link-color';

interface ButtonProps {
  size?: Size;
  variant?: Variant;
  leftIcon?: React.ReactNode;
  rightIcon?: React.ReactNode;
  children: React.ReactNode;
  onClick?: () => void;
  className?: string;
  disabled?: boolean;
  destructive?: boolean;
}

const sizeClasses: Record<Size, string> = {
  xs: 'h-[22px] rounded-lg px-1.5 text-xs btn-xs gap-1',
  s: 'h-[28px] rounded-lg px-1.5 text-sm btn-s gap-1.5',
  sm: 'h-[32px] rounded-[10px] px-2 text-sm btn-sm gap-2',
  md: 'h-[36px] rounded-xl px-[12px] text-sm btn-md gap-2',
  xl: 'h-[44px] rounded-xl px-[16px] text-base btn-xl gap-2.5',
};

const variantClasses: Record<Variant, string> = {
  'primary-glow': 'bg-[#060510] btn-primary-glow',
  primary: 'bg-[#060510] btn-primary',
  'primary-blue': 'bg-[#155DFC] btn-primary-blue',
  'secondary-blue': 'bg-[#eff6ff] text-[#1447E6] btn-secondary-blue',
  'secondary-outline': 'bg-[#ffffff] border-color-[#DFE1E6] text-[#060510] btn-secondary-outline',
  'secondary-gray': 'text-[#060510] btn-secondary-gray',
  tertiary: 'bg-[#ffffff] text-[#060510] btn-tertiary',
  'tertiary-outline': 'text-[#060510] btn-tertiary-outline',
  'tertiary-blue': 'text-[#1447E6] btn-tertiary-blue',
  'link-gray': 'text-[#060510] btn-link-gray',
  'link-color': 'text-[#1447E6] btn-link-color',
};

const textColor = {
  'primary-glow': '#ffffff',
  primary: '#ffffff',
  'primary-blue': '#ffffff',
  'secondary-blue': '#1447E6',
  'secondary-outline': '#060510',
  'secondary-gray': '#060510',
  tertiary: '#060510',
  'tertiary-outline': '#060510',
  'tertiary-blue': '#1447E6',
  'link-gray': '#060510',
  'link-color': '#1447E6',
}

const iconColorDict = {
  'secondary-outline': "#a4a4b6",
}

// Helper function to clone icon with color prop
const cloneIconWithColor = (icon: React.ReactNode, color: string): React.ReactNode => {
  if (React.isValidElement(icon)) {
    return React.cloneElement(icon as React.ReactElement<any>, { color });
  }
  return icon;
};

export const Button: React.FC<ButtonProps> = ({
  size = 'sm',
  variant = 'primary',
  leftIcon,
  rightIcon,
  children,
  onClick,
  className = '',
  disabled = false,
  destructive = false
}) => {
  const classNames = `btn ${variantClasses[variant]} ${sizeClasses[size]} inline-flex items-center ${className} ${destructive ? 'btn-destructive' : ''}`;
  const iconColor = destructive ? '#ffffff' : iconColorDict[variant as keyof typeof iconColorDict] || textColor[variant];

  return (
    <button className={classNames} onClick={onClick} disabled={disabled}>
      {leftIcon && <span className="aspect-square btn-icon">{cloneIconWithColor(leftIcon,  iconColor)}</span>}
      <span className="font-medium btn-text" style={{ color: destructive ? '#ffffff' : textColor[variant] }}>{children}</span>
      {rightIcon && <span className="aspect-square btn-icon">{cloneIconWithColor(rightIcon, iconColor)}</span>}
    </button>
  );
};
