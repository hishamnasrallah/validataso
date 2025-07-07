import React from 'react';

export type AvatarColor = 'green' | 'purple';
export type AvatarSize = '12' | '16' | '24' | '32' | '40' | '72';

interface AvatarProps {
    size?: AvatarSize;
    image?: string;
    letter: string;
    color: AvatarColor;
    type: 'rounded' | 'square';
  }

const colorClasses: Record<AvatarColor, string> = {
  green: 'bg-green-500 text-white',
  purple: 'bg-purple-500 text-white',
};

const sizeClasses: Record<AvatarSize, string> = {
  '12': 'w-3 h-3 text-[6px]',
  '16': 'w-4 h-4 text-[8px]',
  '24': 'w-6 h-6 text-sm',
  '32': 'w-8 h-8 text-sm',
  '40': 'w-10 h-10 text-base',
  '72': 'w-[72px] h-[72px] text-xl',
};

export const Avatar: React.FC<AvatarProps> = ({
    size = '16',
    type = "rounded",
    image = null,
    letter = "M",
    color = "green"
  }) => {  
    const baseClasses = "avatar flex items-center justify-center font-medium";
    const shapeClasses = type === "rounded" ? "rounded-full" : "rounded-md";
    const colorClass = colorClasses[color];
    const sizeClass = sizeClasses[size];
    
    const className = `${baseClasses} ${shapeClasses} ${colorClass} ${sizeClass}`;
    
    return (
      <div className={className}>
        {image ? (
          <img 
            src={image} 
            alt="Avatar" 
            className={`object-cover w-full h-full ${shapeClasses}`}
          />
        ) : (
          <span>{letter}</span>
        )}
      </div>
    );
  };
  