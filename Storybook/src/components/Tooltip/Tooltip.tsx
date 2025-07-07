import './tooltip.scss';

interface TooltipProps {
    text: string;
    children: React.ReactNode;
    direction?: 'top' | 'bottom' | 'left' | 'right';
    variation?: 'default' | 'blur';
}

export const Tooltip: React.FC<TooltipProps> = ({
    text,
    children,
    direction = 'top',
    variation = 'default'
}) => {
    return (
        <div className={`relative flex items-center justify-center tooltip tooltip-${direction} tooltip-${variation}`}>
            <div className="tooltip-item absolute rounded-md px-2 py-0.5">
                {text}
                <div className="tooltip-item-arrow flex items-center justify-center">
                    <svg width="5" height="10" viewBox="0 0 5 10" fill="none" xmlns="http://www.w3.org/2000/svg">
                        <path d="M4.29237 5.70637L-0.000732422 10.0007L-0.000732859 -0.000736018L4.29226 4.29226C4.68275 4.68274 4.6828 5.31583 4.29237 5.70637Z" fill="#121217" fill-opacity="0.7"/>
                    </svg>
                </div>
            </div>
            {children}
        </div>
    )
}