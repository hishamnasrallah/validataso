import { AcceptIcon } from '@/icons/AcceptIcon';
import './copyButton.scss';
import { CopyIcon } from '@/icons/CopyIcon';
import { useState } from 'react';

interface CopyButtonProps {
    text: string;
    className?: string;
    onClick?: () => void;
}

const CopyButton: React.FC<CopyButtonProps> = ({
    text,
    className,
    onClick
}) => {
    const [copied, setCopied] = useState(false);

    const handleCopy = () => {
        navigator.clipboard.writeText(text);
        setCopied(true);
        setTimeout(() => setCopied(false), 2000);
    }

    const handleClick = () => {
        handleCopy();
        onClick && onClick();
    }

    return (
        <button className={`copy-button inline-flex items-center rounded-[10px] bg-[#f7f7f7] px-2 py-1 gap-2 ${className || ''} ${copied && 'copied'}`} onClick={handleClick} title={`Copy ${text}`}> 
            <div className="copy-button-icon aspect-square w-4 h-4">
                <CopyIcon color="#9999ad" className="w-4 h-4 copy-button-icon-copy" />
                <AcceptIcon color="#00a63e" className="w-4 h-4 copy-button-icon-copied" />
            </div>
            <div className="copy-button-text">
                <span className="text-sm text-[#060510] copy-button-text-copy">Copy {text}</span>
                <span className="text-sm text-[#032e15] copy-button-text-copied">{text} copied</span>
            </div>
        </button>
    )
}

export default CopyButton;