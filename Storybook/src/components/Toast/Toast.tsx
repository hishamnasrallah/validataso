import React from 'react';
import { AcceptIcon } from '../../icons/AcceptIcon';
import { CloseIcon } from '../../icons/CloseIcon';
import { WarningFillIcon } from '../../icons/WarningFillIcon';
import { InfoFillIcon } from '../../icons/InfoFillIcon';
import './toast.scss';

export type ToastVariant = 'success' | 'error' | 'warning' | 'info';

interface ToastProps {
  variant?: ToastVariant;
  title: string;
  description?: string;
  onClose?: () => void;
  className?: string;
}

const Toast: React.FC<ToastProps> = ({
  variant = 'success',
  title,
  description,
  onClose,
  className = ''
}) => {
  const getIcon = () => {
    switch (variant) {
      case 'success':
        return <AcceptIcon color="#00a63e" className="w-4 h-4 drop-shadow-[0_2px_8px_rgba(0,166,62,0.25)]" />;
      case 'error':
        return <WarningFillIcon color="#c80016" className="w-4 h-4 drop-shadow-[0_2px_8px_rgba(200,0,22,0.25)]" />;
      case 'warning':
        return <WarningFillIcon color="#f48e2f" className="w-4 h-4 drop-shadow-[0_2px_8px_rgba(244,142,47,0.25)]" />;
      case 'info':
        return <InfoFillIcon color="#155dfc" className="w-4 h-4 drop-shadow-[0_2px_8px_rgba(21,93,252,0.25)]" />;
      default:
        return <AcceptIcon color="#00a63e" className="w-4 h-4" />;
    }
  };

  return (
    <div className={`toast toast-${variant} ${className}`}>
      <div className="toast-content">
        <div className="toast-icon-content">
          <div className="toast-icon">
            {getIcon()}
          </div>
          <div className="toast-text-wrap">
            <div className="toast-title">
              {title}
            </div>
            {description && (
              <div className="toast-description">
                {description}
              </div>
            )}
          </div>
        </div>
        {onClose && (
          <div className="toast-close-wrapper">
            <button
              className="toast-close-button"
              onClick={onClose}
              aria-label="Close toast"
            >
              <CloseIcon color="#9999ad" className="w-4 h-4" />
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default Toast;