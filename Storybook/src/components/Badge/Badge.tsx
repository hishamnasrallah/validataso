import React from 'react';

export type BadgeColor = 'green' | 'orange' | 'blue' | 'red' | 'gray';
export type BadgeType = 'outline' | 'flat';
export type BadgeSize = 'xs' | 'sm';
export type BadgeCategory = 'confidence' | 'normal' | 'user';

interface BadgeProps {
  category?: BadgeCategory;
  children: string;
  leftIcon?: React.ReactNode;
  rightIcon?: React.ReactNode;
  color: BadgeColor;
  type: BadgeType;
  size: BadgeSize;
}

const sizeClasses: Record<BadgeSize, string> = {
  xs: 'h-[22px] px-2 text-xs rounded-md',
  sm: 'h-[28px] px-3 text-sm rounded-lg',
};

const colorClasses: Record<BadgeColor, Record<BadgeType, string>> = {
  green: {
    flat: 'bg-green-100 text-green-800',
    outline: 'bg-transparent border border-green-300 text-green-700',
  },
  blue: {
    flat: 'bg-blue-100 text-blue-800',
    outline: 'bg-transparent border border-blue-300 text-blue-700',
  },
  red: {
    flat: 'bg-red-100 text-red-800',
    outline: 'bg-transparent border border-red-300 text-red-700',
  },
  orange: {
    flat: 'bg-orange-100 text-orange-800',
    outline: 'bg-transparent border border-orange-300 text-orange-700',
  },
  gray: {
    flat: 'bg-gray-100 text-gray-800',
    outline: 'bg-transparent border border-gray-300 text-gray-700',
  },
};

const confidenceIcons: Record<string, string> = {
  'High confidence': '●',
  'Moderate confidence': '▲',
  'Low confidence': '●',
};

export const Badge: React.FC<BadgeProps> = ({
    category = 'normal',
    children,
    leftIcon,
    rightIcon,
    color,
    type,
    size
  }) => {  
    const baseClasses = 'inline-flex items-center gap-1 font-medium whitespace-nowrap';
    const sizeClass = sizeClasses[size];
    const colorClass = colorClasses[color][type];
    
    const className = `${baseClasses} ${sizeClass} ${colorClass}`;
    
    // Auto-generate icons for confidence category
    let finalLeftIcon = leftIcon;
    if (category === 'confidence' && !leftIcon) {
      const iconSymbol = confidenceIcons[children];
      if (iconSymbol) {
        finalLeftIcon = <span className="text-current">{iconSymbol}</span>;
      }
    }
    
    return (
      <span className={className}>
        {finalLeftIcon && <span className="flex items-center">{finalLeftIcon}</span>}
        <span>{children}</span>
        {rightIcon && <span className="flex items-center">{rightIcon}</span>}
      </span>
    );
  };
  