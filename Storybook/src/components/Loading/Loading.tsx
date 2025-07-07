import './loading.scss';

import { LoadingBlueIcon } from '../../icons/LoadingBlueIcon';
import { LoadingDarkIcon } from '../../icons/LoadingDarkIcon';
import { LoadingLightIcon } from '../../icons/LoadingLightIcon';

interface LoadingProps {
    color: 'light' | 'dark' | 'blue';
    size: 'small' | 'medium' | 'large';
}

export const Loading: React.FC<LoadingProps> = ({
    color = 'light',
    size = 'medium'
}) => {
    const sizeClasses = {
        small: 'w-4 h-4',
        medium: 'w-8 h-8',
        large: 'w-12 h-12'
    }
    return (
        <div className="loading flex items-center justify-center">
            <div className={`loading-spinner aspect-square ${sizeClasses[size]}`}>
                {color === 'light' && <LoadingLightIcon className={sizeClasses[size]} />}
                {color === 'dark' && <LoadingDarkIcon className={sizeClasses[size]} />}
                {color === 'blue' && <LoadingBlueIcon className={sizeClasses[size]} />}
            </div>
        </div>
    )
}