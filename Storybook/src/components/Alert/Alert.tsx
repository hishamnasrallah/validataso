import React from 'react';
import { CheckIcon } from '../../icons/CheckIcon';
import { TriangleErrorDefaultIcon } from '../../icons/TriangleErrorDefaultIcon';
import { WarningFillIcon } from '../../icons/WarningFillIcon';
import { InfoFillIcon } from '../../icons/InfoFillIcon';

interface AlertProps {
    type: 'success' | 'error' | 'warning' | 'info';
    text: string;
}

const Alert: React.FC<AlertProps> = ({
    type,
    text,
}) => {
    const getAlertClasses = () => {
        const baseClasses = "flex items-center gap-2 p-1.5 rounded-lg";
        
        switch (type) {
            case 'success':
                return `${baseClasses} bg-green-50 text-green-800`;
            case 'error':
                return `${baseClasses} bg-[#fff2f2]`;
            case 'warning':
                return `${baseClasses} bg-[#FEF4EB]`;
            case 'info':
                return `${baseClasses} bg-[#f7f7f8]`;
            default:
                return baseClasses;
        }
    };

    const getColor = () => {
        switch (type) {
            case 'success':
                return '#00a63e';
            case 'error':
                return '#c80016';
            case 'warning':
                return '#f48e2f';
            case 'info':
                return '#9999ad';
            default:
                return '#000000';
        }
    }

    return (
        <div className={getAlertClasses()}>
            <div className="flex-shrink-0">
                <WarningFillIcon color={getColor()} className="w-4 h-4" />
            </div>
            <div className="text-xs font-medium text-[#060510]">
                {text}
            </div>
        </div>
    );
};

export default Alert;