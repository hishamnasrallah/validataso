import React from 'react';
import './tab.scss';

interface TabProps {
    label: string;
    number?: number;
    size: 'sm' | 'md';
    disabled?: boolean;
    active?: boolean;
    onClick?: () => void;
    icon?: React.ReactNode;
}

const Tab: React.FC<TabProps> = ({
    label,
    number,
    size = 'md',
    disabled = false,
    active = false,
    onClick,
    icon
}) => {
    const sizeClasses = {
        sm: 'tab-sm gap-1.5 px-2 py-1',
        md: 'tab-md gap-2 px-2 py-1.5'
    };

    const handleClick = () => {
        if (!disabled && onClick) {
            onClick();
        }
    };

    return (
        <div 
            className={`tab ${sizeClasses[size]} flex items-center rounded-lg justify-center ${disabled ? 'tab-disabled' : ''}`}
            onClick={handleClick}
            role="tab"
            tabIndex={disabled ? -1 : 0}
            aria-selected={active}
            aria-disabled={disabled}
        >
            {icon && (
                <div className="tab-icon">
                    {icon}
                </div>
            )}
                <span className="tab-label text-sm leading-5 font-medium text-[#060510]">{label}</span>
                {number !== undefined && (
                    <div className="tab-number bg-[#fff] aspect-square">
                        {number}
                    </div>
                )}
        </div>
    );
};

export default Tab;