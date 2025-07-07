import React, { useRef } from 'react';
import { AiIcon } from '../../icons/AiIcon';
import { WarningFillIcon } from '../../icons/WarningFillIcon';
import { Link3Icon } from '@/icons/Link3Icon';
import { WarningOutlineIcon } from '@/icons/WarningOutlineIcon';
import { CloseIcon } from '@/icons/CloseIcon';

interface AiAlertProps {
    type: 'warning' | 'default';
    name: string;
    text: string;
    link: string;
}

const AiAlert: React.FC<AiAlertProps> = ({
    type,
    name,
    text,
    link,
}) => {
    const alertRef = useRef<HTMLDivElement>(null);
    const getAlertClasses = () => {
        const baseClasses = "flex gap-2 p-4 border items-start m-2 aialert";
        
        switch (type) {
            case 'warning':
                return `${baseClasses} bg-[#FFF2F2] aialert rounded-[20px] border-[#FFC9CA]`;
            default:
                return `${baseClasses} bg-transparent aialert rounded-[20px]`;
        }
    };

    const handleClose = () => {
        if (alertRef.current) {
            alertRef.current.remove();
        }
    };

    return (
        <div ref={alertRef} className={getAlertClasses()}>
            <div className="flex-shrink-0 py-1">
                <WarningOutlineIcon color={type === 'warning' ? "#A50319" : "#060510"} className="w-4 h-4 " />
            </div>
            <div className="flex-1">
                <div className={`text-base font-medium mb-1 ${type === 'warning' ? 'text-[#A50319]' : 'text-[#060510]'}`}>
                    {name}
                </div>
                <div className="text-sm text-[#6A6A7E]">
                    {text}
                </div>
                {link && (
                    <a
                        href={link}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="flex items-center gap-2 mt-2 text-sm font-medium underline hover:no-underline transition-all duration-200 text-[#060510]"
                    >
                        <span className='text-underline'>
                        Visit provider
                        </span>
                    <Link3Icon color="#9999ad" className="w-4 h-4" />
                    </a>
            )}
            </div>
            <button onClick={handleClose}>
                <CloseIcon color="#9999ad" className="w-4 h-4" />
            </button>
        </div>
    );
};

export default AiAlert;